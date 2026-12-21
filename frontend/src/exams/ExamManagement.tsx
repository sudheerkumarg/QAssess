import { useEffect, useState, type FormEvent } from "react";
import { message, request, type Category } from "../questions/questionApi";
import "../questions/questionBank.css";
import "./exams.css";
import ExamDetails, { type ExamAction } from "./ExamDetails";
import ExamWizard from "./ExamWizard";
import { dateLabel, EXAM_STATUSES, examUrl, type Exam, type ExamPermissions, type ExamStatus, type ExamSummary, type Page } from "./examApi";

type Screen = { type: "list" } | { type: "details"; exam: Exam } | { type: "wizard"; exam: Exam | null };
type ExamTotals = Record<"total" | ExamStatus, number>;
const defaultFilters = { search: "", category: "", status: "" };
const actionMessages: Record<ExamAction, [string, string]> = {
  publish: ["Publish this exam and save a new immutable version?", "Exam published."],
  unpublish: ["Unpublish this exam? Its published history will remain available.", "Exam unpublished."],
  reopen: ["Reopen this exam for editing? Its published history will remain available.", "Exam reopened as a draft."],
  duplicate: ["Create a new draft copy of this exam?", "Exam duplicated as a draft."],
  delete: ["Permanently delete this draft?", "Draft deleted."],
  archive: ["Archive this exam? Existing attempts and versions will be kept.", "Exam archived."],
};
type BulkAction = "delete" | "archive" | "publish" | "unpublish";

export default function ExamManagement({ csrfToken, permissions }: {
  csrfToken: string;
  permissions: ExamPermissions;
}) {
  const [screen, setScreen] = useState<Screen>(() => permissions.add && new URLSearchParams(location.search).has("create")
    ? { type: "wizard", exam: null } : { type: "list" });
  const [categories, setCategories] = useState<Category[]>([]);
  const [totals, setTotals] = useState<ExamTotals | null>(null);
  const [list, setList] = useState<Page<ExamSummary> | null>(null);
  const [page, setPage] = useState(1);
  const [filter, setFilter] = useState(() => ({ ...defaultFilters, search: new URLSearchParams(location.search).get("search") ?? "" }));
  const [query, setQuery] = useState(filter);
  const [reload, setReload] = useState(0);
  const [loading, setLoading] = useState(true);
  const [busy, setBusy] = useState(false);
  const [loadError, setLoadError] = useState("");
  const [listError, setListError] = useState("");
  const [operationError, setOperationError] = useState("");
  const [notice, setNotice] = useState("");
  const [selectedIds, setSelectedIds] = useState<number[]>([]);
  const [bulkAction, setBulkAction] = useState<BulkAction | "">("");

  useEffect(() => {
    if (!permissions.view && !permissions.add) return;
    const controller = new AbortController();
    const options = { signal: controller.signal };
    setLoadError("");
    Promise.all([
      request<Category[]>("/api/categories/", options),
      permissions.view ? request<ExamTotals>(`${examUrl}summary/`, options) : Promise.resolve(null),
    ]).then(([catalog, summary]) => {
      if (!controller.signal.aborted) { setCategories(catalog); setTotals(summary); }
    }).catch(error => { if (!controller.signal.aborted) setLoadError(message(error)); });
    return () => controller.abort();
  }, [permissions.view, permissions.add, reload]);

  useEffect(() => {
    if (!permissions.view) return;
    const controller = new AbortController();
    const params = new URLSearchParams({ page: String(page) });
    for (const [key, value] of Object.entries(query)) if (value) params.set(key, value);
    setLoading(true);
    setListError("");
    request<Page<ExamSummary>>(`${examUrl}?${params}`, { signal: controller.signal })
      .then(result => { if (!controller.signal.aborted) setList(result); })
      .catch(error => { if (!controller.signal.aborted) { setList(null); setListError(message(error)); } })
      .finally(() => { if (!controller.signal.aborted) setLoading(false); });
    return () => controller.abort();
  }, [permissions.view, page, query, reload]);

  function refresh() {
    setReload(value => value + 1);
  }

  useEffect(() => {
    const id = new URLSearchParams(location.search).get("exam");
    if (!permissions.view || !id || !/^\d+$/.test(id)) return;
    const controller = new AbortController();
    request<Exam>(`${examUrl}${id}/`, { signal: controller.signal })
      .then(exam => {
        if (!controller.signal.aborted) {
          const configure = new URLSearchParams(location.search).has("configure");
          setScreen(configure && permissions.change && exam.state === "draft" ? { type: "wizard", exam } : { type: "details", exam });
        }
      })
      .catch(failure => { if (!controller.signal.aborted) setOperationError(message(failure)); });
    return () => controller.abort();
  }, [permissions.view, permissions.change]);

  function go(next: Screen) {
    setOperationError("");
    setScreen(next);
  }

  async function view(id: number) {
    setBusy(true);
    setOperationError("");
    setNotice("");
    try {
      go({ type: "details", exam: await request<Exam>(`${examUrl}${id}/`) });
    } catch (error) {
      setOperationError(message(error));
    } finally {
      setBusy(false);
    }
  }

  async function runAction(exam: Exam, action: ExamAction) {
    const [confirmation, success] = actionMessages[action];
    if (busy || !window.confirm(confirmation)) return;
    setBusy(true);
    setOperationError("");
    setNotice("");
    try {
      const options = { headers: { "X-CSRFToken": csrfToken } };
      if (action === "delete") {
        await request<void>(`${examUrl}${exam.id}/`, { method: "DELETE", ...options });
        setPage(1);
        go({ type: "list" });
        setNotice(success);
      } else {
        const result = await request<Exam & { omitted_question_count?: number }>(`${examUrl}${exam.id}/${action}/`, {
          method: "POST", ...options,
        });
        go({ type: "details", exam: result });
        setNotice(result.omitted_question_count
          ? `${success} ${result.omitted_question_count} unavailable question(s) were excluded.`
          : success);
      }
      refresh();
    } catch (error) {
      setOperationError(message(error));
    } finally {
      setBusy(false);
    }
  }

  function applyFilters(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy) return;
    setPage(1);
    setQuery({ ...filter, search: filter.search.trim() });
  }

  useEffect(() => setSelectedIds([]), [query]);

  async function selectMatchingExams() {
    setBusy(true);
    setOperationError("");
    try {
      const ids: number[] = [];
      const params = new URLSearchParams(query);
      for (let number = 1; ; number += 1) {
        params.set("page", String(number));
        const result = await request<Page<ExamSummary>>(`${examUrl}?${params}`);
        if (result.count > 1000) throw new Error("Narrow the filters to at most 1,000 exams.");
        ids.push(...result.results.map(exam => exam.id));
        if (!result.next) break;
      }
      setSelectedIds([...new Set(ids)]);
    } catch (error) {
      setOperationError(message(error));
    } finally {
      setBusy(false);
    }
  }

  async function applyBulkAction() {
    if (!bulkAction || !selectedIds.length || busy ||
        !window.confirm(`${bulkAction} ${selectedIds.length} selected exams? The server will reject ineligible exams.`)) return;
    setBusy(true);
    const failed: number[] = [];
    const errors: string[] = [];
    for (const id of selectedIds) {
      try {
        await request(`${examUrl}${id}/${bulkAction === "delete" ? "" : `${bulkAction}/`}`, {
          method: bulkAction === "delete" ? "DELETE" : "POST", headers: { "X-CSRFToken": csrfToken },
        });
      } catch (failure) {
        failed.push(id);
        errors.push(`#${id}: ${message(failure)}`);
      }
    }
    setNotice(`${selectedIds.length - failed.length} succeeded. ${failed.length} failed.`);
    setOperationError(errors.slice(0, 10).join(" · "));
    setSelectedIds(failed);
    setPage(1);
    refresh();
    setBusy(false);
  }

  return <div className="question-bank">
    {notice && <p className="question-notice" role="status">{notice}</p>}
    {operationError && <p className="form-error" role="alert">{operationError}</p>}
    {screen.type === "wizard" && <ExamWizard exam={screen.exam} categories={categories} csrfToken={csrfToken}
      canPublish={permissions.change} onCancel={() => go(screen.exam ? { type: "details", exam: screen.exam } : { type: "list" })}
      onSaved={(exam, text) => { go({ type: "details", exam }); setNotice(text); setPage(1); refresh(); }} />}
    {screen.type === "details" && <ExamDetails key={`${screen.exam.id}-${screen.exam.state}-${screen.exam.latest_version}`}
      exam={screen.exam} permissions={permissions} busy={busy}
      onAction={action => void runAction(screen.exam, action)}
      onEdit={() => { setNotice(""); go({ type: "wizard", exam: screen.exam }); }} onBack={() => go({ type: "list" })} />}
    {screen.type === "list" && <>
      {permissions.add && <div className="question-actions">
        <button className="staff-primary" disabled={!categories.length} onClick={() => { setNotice(""); go({ type: "wizard", exam: null }); }}>Create exam</button>
      </div>}
      {!permissions.view && <p>Your account does not have exam viewing permission.</p>}
      {totals && <section className="question-summary" aria-label="Exam status totals">
        <div className="question-grid">
          {Object.entries({ Total: totals.total, Draft: totals.draft, Published: totals.published,
            Unpublished: totals.unpublished, Archived: totals.archived, Expired: totals.expired }).map(([label, value]) =>
            <div key={label} className="staff-card question-summary-card"><strong>{label}</strong><span>{value}</span></div>,
          )}
        </div>
      </section>}
      {loadError && <p className="form-error" role="alert">{loadError}</p>}
      {permissions.view && <section className="staff-card question-panel" aria-labelledby="exams-heading">
        <h2 id="exams-heading">Exams</h2>
        <form onSubmit={applyFilters} className="question-filters exam-filter-form">
          <label>Search exams<input type="search" maxLength={200} value={filter.search} placeholder="Search title or description"
            onChange={event => setFilter({ ...filter, search: event.target.value })} /></label>
          <label>Category<select value={filter.category} onChange={event => setFilter({ ...filter, category: event.target.value })}>
            <option value="">All categories</option>
            {categories.map(category => <option key={category.code} value={category.code}>{category.code}</option>)}
          </select></label>
          <label>Status<select value={filter.status} onChange={event => setFilter({ ...filter, status: event.target.value })}>
            <option value="">All statuses</option>
            {Object.entries(EXAM_STATUSES).map(([key, label]) => <option key={key} value={key}>{label}</option>)}
          </select></label>
          <div className="question-actions">
            <button type="submit" className="staff-primary" disabled={busy}>Apply filters</button>
            <button type="button" className="secondary-button" disabled={busy} onClick={() => { setFilter(defaultFilters); setQuery(defaultFilters); setPage(1); }}>Clear</button>
          </div>
        </form>
        {loading && <p role="status">Loading exams…</p>}
        {listError && <p className="form-error" role="alert">{listError}</p>}
        {!loading && list && <>
          {!list.results.length && <p>No exams match these filters.</p>}
          {!!list.results.length && (permissions.change || permissions.delete) && <div className="question-actions">
            <span>{selectedIds.length} selected</span>
            <button type="button" className="secondary-button" disabled={busy} onClick={() => void selectMatchingExams()}>
              Select all {list.count} matching
            </button>
            <button type="button" className="secondary-button" disabled={busy || !selectedIds.length}
              onClick={() => setSelectedIds([])}>Clear selection</button>
            <label>Bulk action <select value={bulkAction} disabled={busy}
              onChange={event => setBulkAction(event.target.value as BulkAction | "")}>
              <option value="">Choose an action</option>
              {permissions.change && <><option value="archive">Archive</option><option value="publish">Publish</option>
                <option value="unpublish">Unpublish</option></>}
              {permissions.delete && <option value="delete">Delete</option>}
            </select></label>
            <button className="staff-primary" disabled={busy || !bulkAction || !selectedIds.length}
              onClick={() => void applyBulkAction()}>Apply</button>
          </div>}
          {!!list.results.length && <div className="question-table-wrap">
            <table className="question-table exam-table">
              <thead><tr>{(permissions.change || permissions.delete) && <th scope="col">Select</th>}
                {["Exam", "Exam ID", "Category", "Duration", "Pool marks", "Passing", "Pool size", "Availability", "Status", "Actions"]
                .map(label => <th key={label} scope="col">{label}</th>)}</tr></thead>
              <tbody>{list.results.map(exam => <tr key={exam.id}>
                {(permissions.change || permissions.delete) && <td><input type="checkbox" checked={selectedIds.includes(exam.id)}
                  aria-label={`Select exam ${exam.id}`} disabled={busy} onChange={event => setSelectedIds(ids =>
                    event.target.checked ? [...ids, exam.id] : ids.filter(id => id !== exam.id)
                  )} /></td>}
                <td>{exam.title}</td><td>{exam.id} <button className="secondary-button" type="button"
                  onClick={() => void navigator.clipboard.writeText(String(exam.id))
                    .then(() => setNotice(`Exam ID ${exam.id} copied.`), () => setOperationError("Could not copy the exam ID."))}>Copy ID</button></td>
                <td>{exam.category}</td><td>{exam.duration_minutes} min</td><td>{exam.total_marks}</td>
                <td>{exam.passing_percentage}%</td><td>{exam.question_count}</td>
                <td><time dateTime={exam.starts_at}>{dateLabel(exam.starts_at)}</time>
                  <span> to </span><time dateTime={exam.ends_at}>{dateLabel(exam.ends_at)}</time></td>
                <td><span className="exam-status" data-status={exam.status}>{EXAM_STATUSES[exam.status]}</span></td>
                <td><button className="secondary-button" disabled={busy} onClick={() => void view(exam.id)}>View</button></td>
              </tr>)}</tbody>
            </table>
          </div>}
          {!!list.count && <nav className="question-pagination" aria-label="Exam pages">
            <span>Page {page} · {list.count} exams</span>
            <button className="secondary-button" disabled={!list.previous} onClick={() => setPage(page - 1)}>Previous</button>
            <button className="secondary-button" disabled={!list.next} onClick={() => setPage(page + 1)}>Next</button>
          </nav>}
        </>}
      </section>}
      {(loadError || listError) && <div><button className="secondary-button" onClick={() => { setPage(1); refresh(); }}>Retry loading</button></div>}
    </>}
  </div>;
}
