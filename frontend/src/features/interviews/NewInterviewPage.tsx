import { useState, startTransition } from "react";
import { useNavigate } from "react-router-dom";
import { ArrowRight, BrainCircuit, BriefcaseBusiness, Layers2, MessageSquareQuote, ServerCog, ShieldEllipsis, type LucideIcon } from "lucide-react";
import { Badge } from "../../components/ui/Badge";
import { Card } from "../../components/ui/Card";
import { SectionHeader } from "../../components/ui/SectionHeader";
import { api } from "../../lib/api";
import type { InterviewMode, RoleTrack } from "../../types/api";

const modes: Array<{ id: InterviewMode; title: string; description: string; icon: LucideIcon }> = [
  { id: "quick_mock", title: "Quick Mock Interview", description: "Short burst for calibration and coaching.", icon: BrainCircuit },
  { id: "full_session", title: "Full Interview Session", description: "Multi-question loop with broad coverage.", icon: Layers2 },
  { id: "behavioral", title: "Behavioral Round", description: "Leadership, conflict, scope, and ownership.", icon: MessageSquareQuote },
  { id: "system_design", title: "AI System Design Round", description: "Architecture, tradeoffs, reliability, and scale.", icon: ServerCog },
  { id: "resume_based", title: "Resume-Based Interview", description: "Pull questions from your shipped work.", icon: BriefcaseBusiness },
  { id: "job_based", title: "Job Description-Based Interview", description: "Stress-test fit against a target role.", icon: ShieldEllipsis },
];

const tracks: Array<{ id: RoleTrack; label: string }> = [
  { id: "ai_engineer", label: "AI Engineer" },
  { id: "generative_ai", label: "Generative AI" },
  { id: "agentic_ai", label: "Agentic AI" },
  { id: "backend_system_design", label: "Backend System Design" },
  { id: "behavioral", label: "Behavioral" },
];

const difficulties = [
  {
    id: "warmup",
    label: "Warmup",
    description: "Supportive calibration round with lower pressure and cleaner prompts.",
  },
  {
    id: "standard",
    label: "Standard",
    description: "Balanced interview loop with realistic senior-level probing.",
  },
  {
    id: "hard",
    label: "Hard",
    description: "Pushback-heavy mode that tests depth, tradeoffs, and precision.",
  },
];

export function NewInterviewPage() {
  const navigate = useNavigate();
  const [mode, setMode] = useState<InterviewMode>("quick_mock");
  const [track, setTrack] = useState<RoleTrack>("ai_engineer");
  const [difficulty, setDifficulty] = useState("standard");
  const [candidateFocus, setCandidateFocus] = useState("Emphasize local-first AI systems, retrieval quality, and production evaluation.");
  const [loading, setLoading] = useState(false);

  async function launchInterview() {
    setLoading(true);
    const question = await api.startInterview({
      mode,
      role_track: track,
      difficulty,
      candidate_focus: candidateFocus,
    });
    startTransition(() => {
      navigate(`/interviews/active/${question.session_id}`, { state: { question } });
    });
    setLoading(false);
  }

  return (
    <div className="space-y-6">
      <SectionHeader
        eyebrow="New Run"
        title="Configure a realistic interview loop"
        subtitle="Use focused modes to practice depth, recruiter polish, and role-targeted AI engineering answers."
      />

      <div className="grid gap-4 xl:grid-cols-[1.2fr_0.8fr]">
        <div className="grid gap-4 md:grid-cols-2">
          {modes.map((item) => (
            <button
              key={item.id}
              onClick={() => setMode(item.id)}
              className={`rounded-[28px] border p-5 text-left transition ${
                mode === item.id
                  ? "border-slate-900 bg-slate-900 text-white shadow-panel"
                  : "border-white/60 bg-white/70 text-slate-700 hover:border-slate-200 hover:bg-white"
              }`}
            >
              <item.icon className={`h-5 w-5 ${mode === item.id ? "text-white" : "text-slate-700"}`} />
              <div className="mt-4 space-y-2">
                <h3 className={`font-display text-lg font-semibold ${mode === item.id ? "text-white" : "text-ink"}`}>{item.title}</h3>
                <p className={`text-sm leading-6 ${mode === item.id ? "text-slate-200" : "text-slate-600"}`}>{item.description}</p>
              </div>
            </button>
          ))}
        </div>

        <Card className="space-y-6">
          <div>
            <p className="text-xs uppercase tracking-[0.22em] text-slate-500">Configuration</p>
            <h3 className="section-title mt-1">Agent orchestration setup</h3>
          </div>

          <div className="space-y-4">
            <div>
              <label className="mb-2 block text-sm font-medium text-slate-700">Role track</label>
              <div className="flex flex-wrap gap-2">
                {tracks.map((item) => (
                  <button
                    key={item.id}
                    onClick={() => setTrack(item.id)}
                    className={`rounded-full px-4 py-2 text-sm transition ${
                      track === item.id ? "bg-ink text-white" : "bg-slate-100 text-slate-700"
                    }`}
                  >
                    {item.label}
                  </button>
                ))}
              </div>
            </div>

            <div>
              <label className="mb-2 block text-sm font-medium text-slate-700">Difficulty</label>
              <div className="grid gap-3 md:grid-cols-3">
                {difficulties.map((item) => (
                  <button
                    key={item.id}
                    onClick={() => setDifficulty(item.id)}
                    className={`rounded-[24px] border px-4 py-4 text-left transition ${
                      difficulty === item.id
                        ? "border-slate-900 bg-slate-900 text-white shadow-soft"
                        : "border-slate-200 bg-slate-50 text-slate-700 hover:border-slate-300 hover:bg-white"
                    }`}
                  >
                    <p className="font-display text-base font-semibold">{item.label}</p>
                    <p className={`mt-2 text-sm leading-6 ${difficulty === item.id ? "text-slate-200" : "opacity-80"}`}>{item.description}</p>
                  </button>
                ))}
              </div>
            </div>

            <div>
              <label className="mb-2 block text-sm font-medium text-slate-700">Candidate focus</label>
              <textarea
                value={candidateFocus}
                onChange={(event) => setCandidateFocus(event.target.value)}
                className="h-32 w-full rounded-3xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-700 outline-none focus:border-cyan-400 focus:ring-4 focus:ring-cyan-100"
              />
            </div>
          </div>

          <div className="rounded-3xl bg-slate-50 p-4">
            <p className="text-xs uppercase tracking-[0.22em] text-slate-500">Active agents</p>
            <div className="mt-3 flex flex-wrap gap-2">
              <Badge label="Interviewer" tone="accent" />
              <Badge label="Evaluator" tone="success" />
              <Badge label="Recruiter" tone="warning" />
              <Badge label="Alignment" tone="default" />
            </div>
          </div>

          <button
            onClick={() => void launchInterview()}
            disabled={loading}
            className="flex w-full items-center justify-center gap-2 rounded-2xl bg-ink px-5 py-4 text-sm font-medium text-white transition hover:bg-slate-800 disabled:bg-slate-300"
          >
            Start Interview
            <ArrowRight className="h-4 w-4" />
          </button>
        </Card>
      </div>
    </div>
  );
}
