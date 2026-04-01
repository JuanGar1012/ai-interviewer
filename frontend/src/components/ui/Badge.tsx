import { cn } from "../../lib/utils";

export function Badge({ label, tone = "default" }: { label: string; tone?: "default" | "success" | "warning" | "accent" }) {
  const tones = {
    default: "border border-slate-700 bg-slate-700 text-white",
    success: "border border-emerald-600 bg-emerald-600 text-white",
    warning: "border border-amber-500 bg-amber-500 text-white",
    accent: "border border-cyan-600 bg-cyan-600 text-white",
  };
  return <span className={cn("inline-flex rounded-full px-3 py-1 text-xs font-medium shadow-soft", tones[tone])}>{label}</span>;
}
