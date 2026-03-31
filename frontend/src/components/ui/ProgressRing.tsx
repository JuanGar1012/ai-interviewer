export function ProgressRing({ value, label }: { value: number; label: string }) {
  const radius = 34;
  const circumference = 2 * Math.PI * radius;
  const normalized = Math.max(0, Math.min(10, value));
  const offset = circumference - (normalized / 10) * circumference;

  return (
    <div className="flex items-center gap-4">
      <svg className="h-20 w-20 -rotate-90" viewBox="0 0 90 90">
        <circle cx="45" cy="45" r={radius} stroke="rgba(148,163,184,0.2)" strokeWidth="10" fill="none" />
        <circle
          cx="45"
          cy="45"
          r={radius}
          stroke="url(#ring)"
          strokeWidth="10"
          strokeLinecap="round"
          strokeDasharray={circumference}
          strokeDashoffset={offset}
          fill="none"
        />
        <defs>
          <linearGradient id="ring" x1="0%" x2="100%">
            <stop offset="0%" stopColor="#0F766E" />
            <stop offset="100%" stopColor="#0EA5E9" />
          </linearGradient>
        </defs>
      </svg>
      <div>
        <div className="text-2xl font-semibold text-ink">{value.toFixed(1)}</div>
        <div className="text-sm text-slate-500">{label}</div>
      </div>
    </div>
  );
}

