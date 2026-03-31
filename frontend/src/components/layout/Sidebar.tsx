import { BrainCircuit, FileStack, Gauge, PlayCircle, Settings2, Sparkles } from "lucide-react";
import { NavLink } from "react-router-dom";
import { cn } from "../../lib/utils";

const navItems = [
  { to: "/", label: "Dashboard", icon: Gauge },
  { to: "/interviews/new", label: "New Interview", icon: PlayCircle },
  { to: "/sessions", label: "Session Review", icon: Sparkles },
  { to: "/documents", label: "Knowledge Base", icon: FileStack },
  { to: "/settings", label: "Settings", icon: Settings2 },
];

export function Sidebar() {
  return (
    <aside className="glass-panel flex h-[calc(100vh-2rem)] w-[280px] flex-col justify-between px-5 py-6">
      <div className="space-y-8">
        <div className="space-y-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-aurora text-ink shadow-soft">
            <BrainCircuit className="h-6 w-6" />
          </div>
          <div>
            <h1 className="font-display text-xl font-semibold tracking-tight text-ink">Agent Interview Lab</h1>
            <p className="text-sm text-slate-500">Local-first coaching for AI engineer interview prep.</p>
          </div>
        </div>

        <nav className="space-y-2">
          {navItems.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              className={({ isActive }) =>
                cn(
                  "flex items-center gap-3 rounded-2xl px-4 py-3 text-sm font-medium transition",
                  isActive ? "bg-ink text-white shadow-soft" : "text-slate-600 hover:bg-slate-100/80",
                )
              }
            >
              <item.icon className="h-4 w-4" />
              <span>{item.label}</span>
            </NavLink>
          ))}
        </nav>
      </div>

      <div className="rounded-3xl border border-slate-200 bg-slate-50 p-4">
        <p className="text-xs font-semibold uppercase tracking-[0.2em] text-slate-500">Portfolio Signal</p>
        <p className="mt-2 text-sm leading-6 text-slate-600">
          Demonstrates local LLM orchestration, RAG, structured evals, persistence, and product-minded UX.
        </p>
      </div>
    </aside>
  );
}

