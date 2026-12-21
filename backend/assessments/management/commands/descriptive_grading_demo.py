from datetime import timedelta
from decimal import Decimal
from uuid import UUID, uuid4

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from assessments.delivery_attempts import finish_attempt, save_answers, start_attempt
from assessments.descriptive_grading import ProviderFailure, configured_provider
from assessments.evaluation_services import queued_descriptive_details
from assessments.exam_services import assigned_questions, distribution_for, publish_exam, replace_questions
from assessments.models import Candidate, Category, EvaluationTask, Exam, ExamAttempt, Question


RUBRIC = {
    "text": "[LOCAL AI DEMO] Explain the purpose of an X12 997 Functional Acknowledgment.",
    "expected_answer": "It acknowledges receipt and reports syntactic acceptance or rejection of transaction sets.",
    "evaluation_guidelines": "Award 2 marks for receipt and 2 marks for syntactic acceptance or rejection.",
}
ANSWER = "The 997 confirms receipt of X12 transactions and reports whether their syntax was accepted or rejected."


class Command(BaseCommand):
    help = "Create a synthetic local submission or inspect descriptive grading for an attempt."

    def add_arguments(self, parser):
        action = parser.add_mutually_exclusive_group(required=True)
        action.add_argument("--create", action="store_true")
        action.add_argument("--attempt", type=UUID)
        action.add_argument("--probe", action="store_true", help="Run the real provider with a synthetic answer.")
        parser.add_argument("--requeue", action="store_true", help="Recover untouched automatic rows skipped by old code.")

    def handle(self, *args, **options):
        if options["requeue"] and not options["attempt"]:
            raise CommandError("--requeue requires --attempt.")
        if options["probe"]:
            provider = configured_provider()
            if provider is None:
                raise CommandError("Local grading provider configuration is missing or invalid.")
            try:
                provider.readiness()
                proposal = provider.propose(RUBRIC, ANSWER, Decimal("4.00"))
            except ProviderFailure as failure:
                raise CommandError(f"Local inference failed ({failure}).") from None
            self.stdout.write(
                f"Validated proposal from {proposal['model']}: {proposal['awarded_marks']} / 4.00. {proposal['feedback']}"
            )
            return
        if options["create"]:
            if not settings.DEBUG:
                raise CommandError("Synthetic fixture creation is available only with DEBUG enabled.")
            attempt_id = self.create_submission()
        else:
            attempt_id = options["attempt"]
        self.inspect_attempt(attempt_id, options["requeue"])

    @staticmethod
    @transaction.atomic
    def create_submission():
        category = Category.objects.filter(code="EDI", is_archived=False).first()
        if category is None:
            raise CommandError("An active EDI category is required for the demo.")
        reference = uuid4().hex[:12]
        candidate = Candidate.objects.create(
            category=category, name="Synthetic Local AI Candidate",
            employee_id=f"LOCAL-AI-{reference}", email=f"local-ai-{reference}@example.test",
        )
        question = Question.objects.create(
            category=category, question_type=Question.Type.DESCRIPTIVE, marks="4.00", difficulty="easy",
            evaluation_mode=Question.EvaluationMode.AUTO, **RUBRIC,
        )
        now = timezone.now()
        exam = Exam.objects.create(
            title=f"[LOCAL AI DEMO] EDI descriptive grading {reference}", category=category,
            duration_minutes=10, passing_percentage="50.00", max_attempts=1,
            starts_at=now - timedelta(minutes=1), ends_at=now + timedelta(minutes=15),
            distribution=distribution_for([question]),
        )
        replace_questions(exam, [question.pk])
        version = publish_exam(exam, None).versions.first()
        attempt = start_attempt(
            {"candidate": candidate.pk, "category": category.code, "invitation": None},
            exam.pk, uuid4(), version.pk,
        )
        save_answers(attempt, {str(question.pk): {
            "value": ANSWER, "review": False, "revision": 1,
        }})
        finish_attempt(attempt, timezone.now(), "manual")
        # Keep the synthetic assessment out of the candidate catalogue.
        exam.state = Exam.State.UNPUBLISHED
        exam.save(update_fields=["state", "updated_at"])
        return attempt.pk

    @transaction.atomic
    def inspect_attempt(self, attempt_id, requeue):
        task = EvaluationTask.objects.select_for_update(of=("self",)).select_related("attempt__version").filter(
            attempt_id=attempt_id,
        ).first()
        if task is None:
            if ExamAttempt.objects.filter(pk=attempt_id, submitted_at__isnull=True).exists():
                raise CommandError("This attempt has not been submitted.")
            raise CommandError("No evaluation task found for this attempt.")
        self.stdout.write(f"Attempt {attempt_id} | published version {task.attempt.version.number}")
        rows = {row.question_id: row for row in task.questions.filter(question_type=Question.Type.DESCRIPTIVE)}
        for snapshot in assigned_questions(task.attempt):
            if snapshot["question_type"] != Question.Type.DESCRIPTIVE:
                continue
            question_id = snapshot["id"]
            row = rows.get(question_id)
            mode = snapshot.get("evaluation_mode", "legacy")
            answer = task.attempt.answers.get(str(question_id), {}).get("value")
            answered = isinstance(answer, str) and bool(answer.strip())
            details = row.automatic_details if row else {}
            if (
                requeue and mode == Question.EvaluationMode.AUTO and answered and row
                and row.status == EvaluationTask.Status.AWAITING and row.awarded_marks is None
                and details == {"fallback_reason": "automatic_grading_unavailable"}
            ):
                details = queued_descriptive_details(timezone.now())
                row.automatic_details = details
                row.save(update_fields=["automatic_details"])
            if not row:
                state = "missing evaluation row"
            elif "proposal" in details:
                state = f"proposal persisted ({details['proposal']['awarded_marks']} / {row.maximum_marks})"
            else:
                state = details.get("job") or details.get("fallback_reason") or "manual review"
            if "attempts" in details:
                state += f" | attempts={details['attempts']}"
            self.stdout.write(
                f"Question {question_id} | mode={mode} | answered={answered} | "
                f"evaluation={row.status if row else 'missing'} | {state}"
            )
