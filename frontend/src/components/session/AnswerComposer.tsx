import { useState } from "react";

export function AnswerComposer({
  onSubmit,
  disabled,
}: {
  onSubmit: (value: string) => Promise<void>;
  disabled?: boolean;
}) {
  const [value, setValue] = useState("");

  return (
    <div className="space-y-3">
      <textarea
        value={value}
        onChange={(event) => setValue(event.target.value)}
        placeholder="Type your answer with architecture choices, tradeoffs, and production examples."
        className="h-52 w-full rounded-3xl border border-slate-200 bg-white px-4 py-4 text-sm text-ink shadow-soft outline-none transition focus:border-cyan-400 focus:ring-4 focus:ring-cyan-100"
      />
      <div className="flex items-center justify-between">
        <p className="text-xs text-slate-500">Tip: lead with your decision, then explain tradeoffs and impact.</p>
        <button
          disabled={disabled || value.trim().length < 20}
          onClick={async () => {
            await onSubmit(value);
            setValue("");
          }}
          className="rounded-2xl bg-ink px-5 py-3 text-sm font-medium text-white transition hover:bg-slate-800 disabled:cursor-not-allowed disabled:bg-slate-300"
        >
          Evaluate Answer
        </button>
      </div>
    </div>
  );
}

