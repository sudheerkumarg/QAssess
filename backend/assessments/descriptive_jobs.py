from uuid import uuid4

from django.db import transaction
from django.utils import timezone

from .descriptive_grading import ProviderFailure
from .models import EvaluationAuditLog, EvaluationTask, Question, QuestionEvaluation


MAX_ATTEMPTS = 3
LEASE_SECONDS = 300


@transaction.atomic
def claim():
    now = int(timezone.now().timestamp())
    task_id = QuestionEvaluation.objects.filter(
        question_type=Question.Type.DESCRIPTIVE, status=EvaluationTask.Status.AWAITING,
        automatic_details__job="queued", automatic_details__available_at__lte=now,
    ).order_by("pk").values_list("task_id", flat=True).first()
    if task_id is None:
        return None
    task = EvaluationTask.objects.select_for_update().select_related("attempt__version").get(pk=task_id)
    row = task.questions.filter(
        status=EvaluationTask.Status.AWAITING, automatic_details__job="queued",
        automatic_details__available_at__lte=now,
    ).order_by("pk").first()
    if row is None:
        return None
    details = row.automatic_details
    if details["attempts"] >= MAX_ATTEMPTS:
        row.automatic_details = {"fallback_reason": "grading_retries_exhausted"}
        row.save(update_fields=["automatic_details"])
        EvaluationAuditLog.objects.create(
            task=task, question=row, action="ai_grading_failed", revision=task.revision, after=row.automatic_details,
        )
        return None
    token = uuid4().hex
    details.update(token=token, available_at=now + LEASE_SECONDS, attempts=details["attempts"] + 1)
    row.save(update_fields=["automatic_details"])
    snapshot = next(question for question in task.attempt.version.questions if question["id"] == row.question_id)
    rubric = {field: snapshot.get(field, "") for field in (
        "text", "expected_answer", "evaluation_guidelines", "language",
    )}
    answer = task.attempt.answers.get(str(row.question_id), {}).get("value") or ""
    return task.pk, row.pk, token, rubric, answer, row.maximum_marks


@transaction.atomic
def record_outcome(task_id, row_id, token, *, proposal=None, failure=None):
    task = EvaluationTask.objects.select_for_update().get(pk=task_id)
    row = task.questions.get(pk=row_id)
    previous = row.automatic_details
    if row.status != EvaluationTask.Status.AWAITING or previous.get("token") != token:
        return "result discarded (claim superseded)"
    if failure and failure.transient and previous["attempts"] < MAX_ATTEMPTS:
        attempt = previous["attempts"]
        row.automatic_details = {
            "job": "queued", "attempts": attempt, "available_at": int(timezone.now().timestamp()) + 15 * 2 ** (attempt - 1),
        }
    else:
        row.automatic_details = (
            {"proposal": proposal, "review_required": True} if proposal else {"fallback_reason": str(failure)}
        )
        EvaluationAuditLog.objects.create(
            task=task, question=row, action="ai_grading_proposed" if proposal else "ai_grading_failed",
            revision=task.revision, after=row.automatic_details,
        )
    row.save(update_fields=["automatic_details"])
    if proposal:
        return "proposal saved for staff review"
    if row.automatic_details.get("job") == "queued":
        return f"retry scheduled ({failure})"
    return f"staff review required ({failure})"


def process_one(provider, *, report=None):
    job = claim()
    if job is None:
        if report:
            report("idle", "No eligible descriptive grading job.")
        return
    task_id, row_id, token, rubric, answer, maximum = job
    label = f"task={task_id} evaluation={row_id}"
    if report:
        report("claim", f"{label} claimed. Starting local inference.")
    try:
        proposal = provider.propose(rubric, answer, maximum)
    except ProviderFailure as failure:
        outcome = record_outcome(task_id, row_id, token, failure=failure)
        if report:
            diagnostic = f" Diagnostic={failure.reason}." if failure.reason else ""
            report("outcome", f"{label} {outcome}.{diagnostic}")
        return failure
    else:
        outcome = record_outcome(task_id, row_id, token, proposal=proposal)
        if report:
            report("outcome", f"{label} {outcome}.")
