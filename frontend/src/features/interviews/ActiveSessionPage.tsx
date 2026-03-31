import { useEffect, useMemo, useState } from "react";
import { useLocation, useParams } from "react-router-dom";
import { Bot, Clock3, Sparkles, Target, type LucideIcon } from "lucide-react";
import { AnswerComposer } from "../../components/session/AnswerComposer";
import { EvaluationPanel } from "../../components/session/EvaluationPanel";
import { Badge } from "../../components/ui/Badge";
import { Card } from "../../components/ui/Card";
import { SectionHeader } from "../../components/ui/SectionHeader";
import { api } from "../../lib/api";
import { formatTrack } from "../../lib/utils";
import type { InterviewQuestionResponse, SessionDetail, SubmitAnswerResponse } from "../../types/api";

export function ActiveSessionPage() {
  const params = useParams();
  const location = useLocation();
  const sessionId = Number(params.sessionId);
  const seededQuestion = (location.state as { question?: InterviewQuestionResponse } | undefined)?.question;

  const [session, setSession] = useState<SessionDetail | null>(null);
  const [currentQuestion, setCurrentQuestion] = useState<InterviewQuestionResponse | null>(seededQuestion ?? null);
  const [latestResult, setLatestResult] = useState<SubmitAnswerResponse | null>(null);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    void api.session(sessionId).then((data) => {
      setSession(data);
      if (!seededQuestion && data.turns.length > 0) {
        const lastTurn = data.turns[data.turns.length - 1];
        setCurrentQuestion({
          session_id: data.id,
          turn_id: lastTurn.id,
          question_index: lastTurn.question_index,
          category: lastTurn.category,
          question: lastTurn.question,
          interviewer_notes: lastTurn.interviewer_notes,
        });
      }
    });
  }, [seededQuestion, sessionId]);

  const scoreboard = useMemo(() => latestResult?.evaluation ?? session?.turns.at(-1)?.evaluation ?? null, [latestResult, session]);

  async function handleSubmit(answer: string) {
    setBusy(true);
    const result = await api.submitAnswer(sessionId, answer);
    setLatestResult(result);
    setSession(result.session);
    setCurrentQuestion(result.next_question ?? null);
    setBusy(false);
  }

  if (!session) {
    return <div className="text-sm text-slate-500">Loading active session...</div>;
  }

  return (
    <div className="space-y-6">
      <SectionHeader
        eyebrow="Active Session"
        title={session.title}
        subtitle="Answer as if you were in a real hiring loop. The evaluator, recruiter, and alignment agents update after each response."
      />

      <div className="grid gap-4 xl:grid-cols-[1.1fr_0.9fr]">
        <div className="space-y-4">
          <Card className="space-y-5">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div className="flex items-center gap-3">
                <div className="rounded-2xl bg-ink p-3 text-white">
                  <Bot className="h-5 w-5" />
                </div>
                <div>
                  <p className="text-xs uppercase tracking-[0.22em] text-slate-500">Interviewer Agent</p>
                  <h3 className="section-title mt-1">Question {currentQuestion?.question_index ?? session.turns.length}</h3>
                </div>
              </div>
              <div className="flex flex-wrap gap-2">
                <Badge label={formatTrack(session.role_track)} tone="accent" />
                <Badge label={session.difficulty} tone="default" />
                <Badge label={session.status} tone="warning" />
              </div>
            </div>

            <div className="rounded-[28px] bg-gradient-to-br from-slate-900 to-slate-700 p-6 text-white">
              <p className="text-xs uppercase tracking-[0.22em] text-slate-300">{currentQuestion?.category ?? "question"}</p>
              <p className="mt-3 text-xl font-medium leading-8">{currentQuestion?.question ?? "Session completed."}</p>
              <p className="mt-4 text-sm text-slate-300">{currentQuestion?.interviewer_notes}</p>
            </div>

            {currentQuestion ? <AnswerComposer onSubmit={handleSubmit} disabled={busy} /> : <CompletedState />}
          </Card>

          <div className="grid gap-4 md:grid-cols-3">
            <MiniStat icon={Target} label="Overall" value={scoreboard ? `${scoreboard.score_overall.toFixed(1)}/10` : "Pending"} />
            <MiniStat icon={Clock3} label="Turns" value={String(session.turns.length)} />
            <MiniStat icon={Sparkles} label="Readiness" value={session.readiness_label ?? "Building"} />
          </div>
        </div>

        <EvaluationPanel
          evaluation={latestResult?.evaluation ?? session.turns.at(-1)?.evaluation}
          recruiter={latestResult?.recruiter_feedback ?? session.turns.at(-1)?.recruiter_feedback}
          alignment={latestResult?.alignment_feedback ?? session.turns.at(-1)?.alignment_feedback}
        />
      </div>
    </div>
  );
}

function MiniStat({ icon: Icon, label, value }: { icon: LucideIcon; label: string; value: string }) {
  return (
    <Card className="flex items-center gap-4">
      <div className="rounded-2xl bg-slate-100 p-3 text-slate-700">
        <Icon className="h-5 w-5" />
      </div>
      <div>
        <p className="text-xs uppercase tracking-[0.18em] text-slate-500">{label}</p>
        <p className="mt-1 text-lg font-semibold text-ink">{value}</p>
      </div>
    </Card>
  );
}

function CompletedState() {
  return (
    <div className="rounded-3xl border border-emerald-200 bg-emerald-50 p-5">
      <p className="font-medium text-emerald-800">Session complete.</p>
      <p className="mt-1 text-sm text-emerald-700">Review the coaching panels and export the session from Session Review.</p>
    </div>
  );
}
