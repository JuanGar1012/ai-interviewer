import { useDeferredValue, useEffect, useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { Download, Search } from "lucide-react";
import { Card } from "../../components/ui/Card";
import { SectionHeader } from "../../components/ui/SectionHeader";
import { api } from "../../lib/api";
import { formatTrack, scoreTone } from "../../lib/utils";
import type { SessionSummary } from "../../types/api";

export function SessionReviewPage() {
  const [sessions, setSessions] = useState<SessionSummary[]>([]);
  const [query, setQuery] = useState("");
  const deferredQuery = useDeferredValue(query);

  useEffect(() => {
    void api.sessions().then(setSessions);
  }, []);

  const filtered = useMemo(() => {
    const lower = deferredQuery.toLowerCase();
    return sessions.filter((session) => `${session.title} ${session.role_track} ${session.mode}`.toLowerCase().includes(lower));
  }, [deferredQuery, sessions]);

  return (
    <div className="space-y-6">
      <SectionHeader
        eyebrow="Session Review"
        title="Historical interviews, trend memory, and export surfaces"
        subtitle="Browse prior sessions to inspect readiness signals, compare categories, and export reports for interview prep."
      />

      <Card className="space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="relative w-full max-w-md">
            <Search className="absolute left-4 top-3.5 h-4 w-4 text-slate-400" />
            <input
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              placeholder="Search sessions"
              className="w-full rounded-2xl border border-slate-200 bg-slate-50 py-3 pl-10 pr-4 text-sm outline-none focus:border-cyan-400"
            />
          </div>
          <div className="rounded-full bg-slate-100 px-3 py-2 text-sm text-slate-600">{filtered.length} sessions</div>
        </div>

        <div className="space-y-3">
          {filtered.map((session) => (
            <div key={session.id} className="grid gap-4 rounded-[28px] border border-slate-200 bg-white p-5 lg:grid-cols-[1.2fr_0.8fr]">
              <div className="space-y-2">
                <div className="flex flex-wrap items-center gap-2">
                  <h3 className="font-display text-lg font-semibold text-ink">{session.title}</h3>
                  <span className="rounded-full bg-slate-100 px-3 py-1 text-xs text-slate-600">{formatTrack(session.role_track)}</span>
                  <span className="rounded-full bg-slate-100 px-3 py-1 text-xs text-slate-600">{session.mode.replaceAll("_", " ")}</span>
                </div>
                <p className="text-sm text-slate-500">
                  {new Date(session.created_at).toLocaleString()} • {session.turn_count} turns • {session.status}
                </p>
              </div>

              <div className="flex flex-wrap items-center justify-between gap-3">
                <div>
                  <p className="text-xs uppercase tracking-[0.2em] text-slate-500">Score</p>
                  <p className={`mt-1 text-2xl font-semibold ${scoreTone(session.score_overall)}`}>
                    {session.score_overall?.toFixed(1) ?? "n/a"}
                  </p>
                </div>
                <div className="flex gap-2">
                  <Link
                    to={`/interviews/active/${session.id}`}
                    className="rounded-2xl bg-ink px-4 py-3 text-sm font-medium text-white"
                  >
                    Open
                  </Link>
                  <a
                    href={`http://localhost:8000/api/v1/sessions/${session.id}/export/markdown`}
                    className="inline-flex items-center gap-2 rounded-2xl bg-slate-100 px-4 py-3 text-sm font-medium text-slate-700"
                  >
                    <Download className="h-4 w-4" />
                    Markdown
                  </a>
                </div>
              </div>
            </div>
          ))}
        </div>
      </Card>
    </div>
  );
}

