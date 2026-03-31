import { useEffect, useState } from "react";
import { Card } from "../../components/ui/Card";
import { SectionHeader } from "../../components/ui/SectionHeader";
import { api } from "../../lib/api";
import type { RuntimeSettings } from "../../types/api";

export function SettingsPage() {
  const [settings, setSettings] = useState<RuntimeSettings | null>(null);

  useEffect(() => {
    void api.runtimeSettings().then(setSettings);
  }, []);

  if (!settings) {
    return <div className="text-sm text-slate-500">Loading settings...</div>;
  }

  return (
    <div className="space-y-6">
      <SectionHeader
        eyebrow="Settings"
        title="Runtime model assignments and local retrieval configuration"
        subtitle="These values come from the backend environment so models can be swapped without changing application logic."
      />

      <div className="grid gap-4 xl:grid-cols-2">
        <Card className="space-y-4">
          <div>
            <p className="text-xs uppercase tracking-[0.22em] text-slate-500">Ollama</p>
            <h3 className="section-title mt-1">Agent model routing</h3>
          </div>
          <SettingRow label="Base URL" value={settings.ollama_base_url} />
          <SettingRow label="Interviewer" value={settings.interviewer_model} />
          <SettingRow label="Evaluator" value={settings.evaluator_model} />
          <SettingRow label="Recruiter" value={settings.recruiter_model} />
          <SettingRow label="Alignment" value={settings.alignment_model} />
        </Card>

        <Card className="space-y-4">
          <div>
            <p className="text-xs uppercase tracking-[0.22em] text-slate-500">Retrieval</p>
            <h3 className="section-title mt-1">Embedding and ranking config</h3>
          </div>
          <SettingRow label="Embeddings model" value={settings.embeddings_model} />
          <SettingRow label="Top K" value={String(settings.retrieval_top_k)} />
          <SettingRow label="Optional FAISS" value={settings.use_faiss_if_available ? "enabled" : "disabled"} />
          <div className="rounded-3xl bg-slate-50 p-4 text-sm leading-6 text-slate-600">
            Future extension points: hard mode interviewer policies, rubric tuning, voice adapters, and richer document ingestion.
          </div>
        </Card>
      </div>
    </div>
  );
}

function SettingRow({ label, value }: { label: string; value: string }) {
  return (
    <div className="flex items-center justify-between rounded-3xl bg-slate-50 px-4 py-3 text-sm">
      <span className="text-slate-500">{label}</span>
      <span className="font-medium text-ink">{value}</span>
    </div>
  );
}

