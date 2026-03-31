import { cn } from "../../lib/utils";

export function Badge({ label, tone = "default" }: { label: string; tone?: "default" | "success" | "warning" | "accent" }) {
  const tones = {
    default: "bg-slate-100 text-slate-700",
    success: "bg-emerald-100 text-emerald-700",
    warning: "bg-amber-100 text-amber-700",
    accent: "bg-cyan-100 text-cyan-700",
  };
  return <span className={cn("inline-flex rounded-full px-3 py-1 text-xs font-medium", tones[tone])}>{label}</span>;
}

