import { useEffect, useState, type FormEvent } from "react";
import { dateLabel, type Page } from "../exams/examApi";
import { message, request, type Category } from "../questions/questionApi";
import "../questions/questionBank.css";
import "../exams/exams.css";
import "./grading.css";
import GradingDetail from "./GradingDetail";
import LiveIntegrity from "./LiveIntegrity";
import { evaluationStatuses, evaluationUrl, type EvaluationDetail, type EvaluationPermissions, type EvaluationRow } from "./evaluationApi";

const emptyFilters = { search: "", status: "", category: "" };
const countLabels = {
  total: "Submitted attempts", pending: "Pending evaluation", auto_graded: "Auto-graded",
  awaiting_manual: "Awaiting manual marking", in_progress: "In progress", completed: "Completed",
};
type Counts = Record<keyof typeof countLabels, number>;
type ExamOverview = {
  exam_id: number; exam__title: string; exam__category__code: string;
  submitted: number; pending: number; awaiting: number; automatic: number; completed: number; average: number | null;
};
const countTones: Record<keyof typeof countLabels, "positive" | "warning" | "info"> = {
  total: "info", pending: "warning", auto_graded: "positive",
  awaiting_manual: "warning", in_progress: "info", completed: "positive",
};

export default function EvaluationQueue({ csrf, permissions }: { csrf: string; permissions: EvaluationPermissions }) {
  const [counts, setCounts] = useState<Counts | null>(null);
  const [categories, setCategories] = useState<Category[]>([]);
  const [rows, setRows] = useState<Page<EvaluationRow> | null>(null);
  const [detail, setDetail] = useState<EvaluationDetail | null>(null);
  const [filters, setFilters] = useState(() => ({ ...emptyFilters, search: new URLSearchParams(location.search).get("search") ?? "" }));
  const [applied, setApplied] = useState(filters);
  const [page, setPage] = useState(1);
  const [reload, setReload] = useState(0);
  const [loading, setLoading] = useState(true);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const [monitorOpen, setMonitorOpen] = useState(false);
  const [examId, setExamId] = useState<number | null>(() => new URLSearchParams(location.search).has("search") ? 0 : null);
  const [examPage, setExamPage] = useState(1);
  const [exams, setExams] = useState<Page<ExamOverview> | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    const options = { signal: controller.signal };
    Promise.all([request<Counts>(evaluationUrl + "summary/", options), request<Category[]>("/api/categories/", options)])
      .then(([summary, catalogue]) => { if (!controller.signal.aborted) { setCounts(summary); setCategories(catalogue); } })
      .catch(failure => { if (!controller.signal.aborted) setError(message(failure)); });
    return () => controller.abort();
  }, [reload]);

  useEffect(() => {
    if (examId !== null) return;
    const controller = new AbortController();
    request<Page<ExamOverview>>(`${evaluationUrl}exams/?page=${examPage}`, { signal: controller.signal })
      .then(value => { if (!controller.signal.aborted) setExams(value); })
      .catch(failure => { if (!controller.signal.aborted) setError(message(failure)); });
    return () => controller.abort();
  }, [examId, examPage, reload]);

  useEffect(() => {
    if (examId === null) return;
    const controller = new AbortController();
    const query = new URLSearchParams({ page: String(page) });
    if (examId) query.set("exam", String(examId));
    Object.entries(applied).forEach(([key, value]) => { if (value) query.set(key, value); });
    setLoading(true);
    request<Page<EvaluationRow>>(`${evaluationUrl}?${query}`, { signal: controller.signal })
      .then(result => { if (!controller.signal.aborted) setRows(result); })
      .catch(failure => { if (!controller.signal.aborted) { setRows(null); setError(message(failure)); } })
      .finally(() => { if (!controller.signal.aborted) setLoading(false); });
    return () => controller.abort();
  }, [applied, page, reload, examId]);

  function openExam(id: number) {
    setFilters(emptyFilters);
    setApplied(emptyFilters);
    setPage(1);
    setRows(null);
    setExamId(id);
  }

  function filter(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setApplied({ ...filters, search: filters.search.trim() });
    setPage(1);
  }

  async function review(id: string) {
    setBusy(true);
    setError("");
    setNotice("");
    try {
      setDetail(await request<EvaluationDetail>(`${evaluationUrl}${id}/`));
    } catch (failure) {
      setError(message(failure));
    } finally {
      setBusy(false);
    }
  }

  return <div className="question-bank">
    {error && <p role="alert" className="form-error">{error}</p>}
    {notice && <p role="status" className="question-notice">{notice}</p>}
    {detail ? <GradingDetail detail={detail} csrf={csrf} permissions={permissions}
      onBack={() => { setDetail(null); setNotice(""); setReload(value => value + 1); }}
      onSaved={(updated, text) => { setDetail(updated); setNotice(text); }} /> : <>
      {counts && <section className="question-summary" aria-label="Evaluation totals">
        <div className="question-grid staff-metrics evaluation-metrics">{(Object.keys(countLabels) as (keyof Counts)[]).map(key =>
          <div key={key} className="staff-card question-summary-card" data-tone={countTones[key]}>
            <strong>{countLabels[key]}</strong><span>{counts[key]}</span>
          </div>,
        )}</div>
      </section>}
      <details className="staff-card question-panel" onToggle={event => setMonitorOpen(event.currentTarget.open)}>
        <summary>Live integrity monitoring</summary>
        {monitorOpen && <LiveIntegrity />}
      </details>
      {examId === null ? <section className="staff-card question-panel">
        <h2>Evaluations by exam</h2>
        <button type="button" className="secondary-button" onClick={() => openExam(0)}>View all attempts</button>
        {!exams && !error && <p role="status">Loading exam evaluations…</p>}
        {error && <button className="secondary-button" onClick={() => { setError(""); setReload(value => value + 1); }}>Retry</button>}
        {exams && !exams.count && <p>No exams have submitted attempts.</p>}
        {!!exams?.results.length && <>
          <div className="question-table-wrap"><table className="question-table">
            <thead><tr>{["Exam", "Exam ID", "Category", "Submitted", "Pending", "Manual marking", "Auto-graded", "Completed", "Average finalized"]
              .map(label => <th key={label} scope="col">{label}</th>)}</tr></thead>
            <tbody>{exams.results.map(exam => <tr key={exam.exam_id}>
              <td><button type="button" className="secondary-button" onClick={() => openExam(exam.exam_id)}>{exam.exam__title}</button></td>
              <td><button type="button" className="secondary-button" aria-label={`Copy exam ID ${exam.exam_id}`}
                onClick={() => void navigator.clipboard.writeText(String(exam.exam_id))
                  .then(() => setNotice(`Exam ID ${exam.exam_id} copied.`), () => setError("Could not copy the exam ID."))}>{exam.exam_id}</button></td>
              <td>{exam.exam__category__code}</td><td>{exam.submitted}</td><td>{exam.pending}</td><td>{exam.awaiting}</td>
              <td>{exam.automatic}</td><td>{exam.completed}</td><td>{exam.average === null ? "—" : `${Number(exam.average).toFixed(2)}%`}</td>
            </tr>)}</tbody>
          </table></div>
          <nav className="question-pagination" aria-label="Evaluation exam pages">
            <button className="secondary-button" disabled={!exams.previous} onClick={() => setExamPage(value => value - 1)}>Previous</button>
            <button className="secondary-button" disabled={!exams.next} onClick={() => setExamPage(value => value + 1)}>Next</button>
          </nav>
        </>}
      </section> : <section className="staff-card question-panel">
        <button type="button" className="secondary-button" onClick={() => setExamId(null)}>Back to exams</button>
        <h2>{examId ? `Evaluation queue · Exam ${examId}` : "Evaluation queue"}</h2>
        <form onSubmit={filter} className="question-filters evaluation-filter-form">
          <label>Search evaluations<input type="search" maxLength={200} value={filters.search} placeholder="Candidate, employee ID, or email"
            onChange={event => setFilters({ ...filters, search: event.target.value })} /></label>
          <label>Category<select value={filters.category} onChange={event => setFilters({ ...filters, category: event.target.value })}>
            <option value="">All categories</option>
            {categories.map(category => <option key={category.code} value={category.code}>{category.code}</option>)}
          </select></label>
          <label>Status<select value={filters.status} onChange={event => setFilters({ ...filters, status: event.target.value })}>
            <option value="">All statuses</option>
            {Object.entries(evaluationStatuses).map(([key, label]) => <option key={key} value={key}>{label}</option>)}
          </select></label>
          <div className="question-actions">
            <button className="staff-primary">Apply filters</button>
            <button className="secondary-button" type="button" onClick={() => {
              setError(""); setFilters(emptyFilters); setApplied({ ...emptyFilters }); setPage(1);
            }}>Clear</button>
          </div>
        </form>
        {loading && <p role="status">Loading evaluations…</p>}
        {!loading && rows && !rows.count && <p>No submitted attempts match these filters.</p>}
        {!loading && rows && !!rows.count && <>
          <div className="question-table-wrap"><table className="question-table">
            <thead><tr>{["Candidate", "Exam", "Category", "Submitted", "Status", "Final marks", "Progress", "Actions"].map(label =>
              <th key={label} scope="col">{label}</th>,
            )}</tr></thead>
            <tbody>{rows.results.map(row => <tr key={row.id}>
              <td>{row.candidate}<br />{row.employee_id}<br />{row.email}</td><td>{row.exam} · #{row.exam_id}</td><td>{row.category}</td>
              <td><time dateTime={row.submitted_at}>{dateLabel(row.submitted_at)}</time></td>
              <td><span className="staff-status" data-tone={row.status === "completed" ? "positive" : row.status === "awaiting_manual" ? "warning" : "info"}>
                {evaluationStatuses[row.status]}
              </span></td><td>{row.final_marks === null ? "—" : `${row.final_marks} / ${row.final_maximum}`}</td>
              <td>Objective {row.objective_evaluated}/{row.objective_total}<br />Descriptive {row.descriptive_evaluated}/{row.descriptive_total}</td>
              <td><button className="secondary-button" disabled={busy} onClick={() => void review(row.id)}>Review attempt</button></td>
            </tr>)}</tbody>
          </table></div>
          <nav className="question-pagination" aria-label="Evaluation queue pages">
            <span>Page {page} · {rows.count} attempts</span>
            <button className="secondary-button" disabled={!rows.previous} onClick={() => setPage(page - 1)}>Previous</button>
            <button className="secondary-button" disabled={!rows.next} onClick={() => setPage(page + 1)}>Next</button>
          </nav>
        </>}
        {error && <button className="secondary-button" onClick={() => { setError(""); setReload(value => value + 1); }}>Retry</button>}
      </section>}
    </>}
  </div>;
}
