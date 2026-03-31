import { useEffect, useState } from "react";
import { Activity, ArrowUpRight, Brain, Layers3, ShieldCheck } from "lucide-react";
import { ScoreTrendChart } from "../../components/charts/ScoreTrendChart";
import { ThemeBarChart } from "../../components/charts/ThemeBarChart";
import { Card } from "../../components/ui/Card";
import { SectionHeader } from "../../components/ui/SectionHeader";
import { api } from "../../lib/api";
import type { DashboardResponse } from "../../types/api";

const metricIcons = [Brain, Layers3, Activity, ShieldCheck];

export function DashboardPage() {
  const [dashboard, setDashboard] = useState<DashboardResponse | null>(null);

  useEffect(() => {
    void api.dashboard().then(setDashboard);
  }, []);

  if (!dashboard) {
    return <div className="text-sm text-slate-500">Loading dashboard...</div>;
  }

  return (
    <div className="space-y-6">
      <SectionHeader
        eyebrow="Command Center"
        title="Interview performance, retrieval coverage, and readiness signals"
        subtitle="Track strengths, recurring weak spots, and the categories that still need sharper production depth."
      />

      <div className="grid gap-4 xl:grid-cols-4">
        {dashboard.kpis.map((kpi, index) => {
          const Icon = metricIcons[index] ?? Brain;
          return (
            <Card key={kpi.label} className="bg-gradient-to-br from-white to-slate-50">
              <div className="flex items-start justify-between">
                <div>
                  <p className="text-xs uppercase tracking-[0.22em] text-slate-500">{kpi.label}</p>
                  <p className="mt-2 text-3xl font-semibold tracking-tight text-ink">{kpi.value}</p>
                </div>
                <div className="rounded-2xl bg-slate-100 p-3 text-slate-700">
                  <Icon className="h-5 w-5" />
                </div>
              </div>
            </Card>
          );
        })}
      </div>

      <div className="grid gap-4 xl:grid-cols-[1.35fr_0.95fr]">
        <Card>
          <div className="mb-4 flex items-center justify-between">
            <div>
              <p className="text-xs uppercase tracking-[0.22em] text-slate-500">Score Trend</p>
              <h3 className="section-title mt-1">Recent answer quality trend</h3>
            </div>
            <div className="rounded-full bg-emerald-50 px-3 py-2 text-sm font-medium text-emerald-700">
              <ArrowUpRight className="mr-1 inline h-4 w-4" />
              {dashboard.readiness_indicator}
            </div>
          </div>
          <ScoreTrendChart data={dashboard.score_trend} />
        </Card>

        <Card>
          <p className="text-xs uppercase tracking-[0.22em] text-slate-500">Category Coverage</p>
          <h3 className="section-title mt-1">What you are practicing most</h3>
          <div className="mt-5 space-y-3">
            {dashboard.category_breakdown.map((item) => (
              <div key={item.label} className="rounded-3xl bg-slate-50 p-4">
                <div className="flex items-center justify-between text-sm text-slate-600">
                  <span>{item.label}</span>
                  <span>{item.count}</span>
                </div>
                <div className="mt-2 h-2 rounded-full bg-slate-200">
                  <div className="h-2 rounded-full bg-gradient-to-r from-cyan-500 to-teal-600" style={{ width: `${item.count * 12}%` }} />
                </div>
              </div>
            ))}
          </div>
        </Card>
      </div>

      <div className="grid gap-4 xl:grid-cols-2">
        <Card>
          <p className="text-xs uppercase tracking-[0.22em] text-slate-500">Weakness Themes</p>
          <h3 className="section-title mt-1">Signals that still limit seniority perception</h3>
          <ThemeBarChart data={dashboard.weakness_themes} color="#EA580C" />
        </Card>
        <Card>
          <p className="text-xs uppercase tracking-[0.22em] text-slate-500">Strength Themes</p>
          <h3 className="section-title mt-1">Signals already landing well</h3>
          <ThemeBarChart data={dashboard.strength_themes} color="#0F766E" />
        </Card>
      </div>
    </div>
  );
}

