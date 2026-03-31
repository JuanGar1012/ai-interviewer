import type { AlignmentFeedback, EvaluatorFeedback, RecruiterFeedback } from "../../types/api";
import { Badge } from "../ui/Badge";
import { Card } from "../ui/Card";
import { ProgressRing } from "../ui/ProgressRing";

export function EvaluationPanel({
  evaluation,
  recruiter,
  alignment,
}: {
  evaluation?: EvaluatorFeedback | null;
  recruiter?: RecruiterFeedback | null;
  alignment?: AlignmentFeedback | null;
}) {
  if (!evaluation) {
    return (
      <Card className="h-full">
        <p className="text-sm text-slate-500">Answer feedback will appear here after submission.</p>
      </Card>
    );
  }

  return (
    <div className="space-y-4">
      <Card className="space-y-5">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <h3 className="section-title">Evaluator Agent</h3>
          <Badge label={evaluation.malformed_output ? "Fallback Parsed" : "Strict JSON"} tone={evaluation.malformed_output ? "warning" : "success"} />
        </div>
        <ProgressRing value={evaluation.score_overall} label="Overall score" />
        <div className="grid gap-3 md:grid-cols-2">
          <Metric label="Technical Depth" value={evaluation.score_technical_depth} />
          <Metric label="Clarity" value={evaluation.score_clarity} />
          <Metric label="Relevance" value={evaluation.score_relevance} />
          <Metric label="Seniority Signal" value={evaluation.score_seniority_signal} />
        </div>
        <ListBlock title="Strengths" items={evaluation.strengths} />
        <ListBlock title="Weaknesses" items={evaluation.weaknesses} />
        <ListBlock title="Follow-up Questions" items={evaluation.follow_up_questions} />
        <div className="rounded-3xl bg-slate-50 p-4">
          <p className="text-xs font-semibold uppercase tracking-[0.2em] text-slate-500">Improved Answer</p>
          <p className="mt-2 text-sm leading-6 text-slate-700">{evaluation.improved_answer}</p>
        </div>
      </Card>

      {recruiter ? (
        <Card className="space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="section-title">Recruiter Agent</h3>
            <Badge label={recruiter.hiring_signal} tone={recruiter.hiring_signal === "strong" ? "success" : recruiter.hiring_signal === "mixed" ? "warning" : "default"} />
          </div>
          <p className="text-sm text-slate-600">{recruiter.recruiter_summary}</p>
          <div className="grid gap-3 md:grid-cols-2">
            <Metric label="Communication" value={recruiter.communication_score} />
            <Metric label="Confidence" value={recruiter.confidence_score} />
          </div>
          <ListBlock title="Communication Tips" items={recruiter.communication_tips} />
        </Card>
      ) : null}

      {alignment ? (
        <Card className="space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="section-title">Alignment Agent</h3>
            <Badge label={`${alignment.fit_score.toFixed(1)} fit`} tone="accent" />
          </div>
          <ListBlock title="Matched Requirements" items={alignment.matched_requirements} />
          <ListBlock title="Missing Signals" items={alignment.missing_signals} />
          <div className="rounded-3xl bg-cyan-50 p-4">
            <p className="text-xs font-semibold uppercase tracking-[0.2em] text-cyan-700">Answer Reframing</p>
            <p className="mt-2 text-sm leading-6 text-cyan-900">{alignment.answer_reframing}</p>
          </div>
        </Card>
      ) : null}
    </div>
  );
}

function Metric({ label, value }: { label: string; value: number }) {
  return (
    <div className="rounded-3xl border border-slate-200 bg-white p-4">
      <p className="text-xs uppercase tracking-[0.2em] text-slate-500">{label}</p>
      <p className="mt-2 text-2xl font-semibold text-ink">{value.toFixed(1)}</p>
    </div>
  );
}

function ListBlock({ title, items }: { title: string; items: string[] }) {
  return (
    <div>
      <p className="text-xs font-semibold uppercase tracking-[0.2em] text-slate-500">{title}</p>
      <ul className="mt-3 space-y-2 text-sm text-slate-600">
        {items.map((item) => (
          <li key={item} className="rounded-2xl bg-slate-50 px-3 py-2">
            {item}
          </li>
        ))}
      </ul>
    </div>
  );
}

