import { useDeferredValue, useEffect, useMemo, useState } from "react";
import { Search, Upload } from "lucide-react";
import { Card } from "../../components/ui/Card";
import { SectionHeader } from "../../components/ui/SectionHeader";
import { api } from "../../lib/api";
import type { DocumentRecord, SearchResult } from "../../types/api";

export function DocumentsPage() {
  const [documents, setDocuments] = useState<DocumentRecord[]>([]);
  const [name, setName] = useState("New Project Notes");
  const [kind, setKind] = useState("project_notes");
  const [content, setContent] = useState("Describe the AI system, your role, the tradeoffs, and what outcomes you improved.");
  const [query, setQuery] = useState("");
  const deferredQuery = useDeferredValue(query);
  const [searchResults, setSearchResults] = useState<SearchResult[]>([]);

  useEffect(() => {
    void api.documents().then(setDocuments);
  }, []);

  useEffect(() => {
    if (!deferredQuery.trim()) {
      setSearchResults([]);
      return;
    }
    void api.searchDocuments(deferredQuery).then(setSearchResults);
  }, [deferredQuery]);

  const documentKinds = useMemo(() => ["resume", "job_description", "project_notes", "story_bank", "general_notes"], []);

  async function handleCreate() {
    const created = await api.createDocument({ name, kind, content });
    setDocuments((current) => [created, ...current]);
  }

  return (
    <div className="space-y-6">
      <SectionHeader
        eyebrow="Knowledge Base"
        title="Local retrieval context for resume, JD, and project evidence"
        subtitle="Upload or paste supporting material so the interviewer and alignment agents can ask sharper questions and tailor feedback."
      />

      <div className="grid gap-4 xl:grid-cols-[1fr_1fr]">
        <Card className="space-y-4">
          <div>
            <p className="text-xs uppercase tracking-[0.22em] text-slate-500">Add Context</p>
            <h3 className="section-title mt-1">Manual document intake</h3>
          </div>
          <input
            value={name}
            onChange={(event) => setName(event.target.value)}
            className="w-full rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm outline-none focus:border-cyan-400"
            placeholder="Document name"
          />
          <div className="flex flex-wrap gap-2">
            {documentKinds.map((value) => (
              <button
                key={value}
                onClick={() => setKind(value)}
                className={`rounded-full px-4 py-2 text-sm ${kind === value ? "bg-ink text-white" : "bg-slate-100 text-slate-700"}`}
              >
                {value.replaceAll("_", " ")}
              </button>
            ))}
          </div>
          <textarea
            value={content}
            onChange={(event) => setContent(event.target.value)}
            className="h-56 w-full rounded-3xl border border-slate-200 bg-white px-4 py-3 text-sm outline-none focus:border-cyan-400"
          />
          <button onClick={() => void handleCreate()} className="inline-flex items-center gap-2 rounded-2xl bg-ink px-5 py-3 text-sm font-medium text-white">
            <Upload className="h-4 w-4" />
            Save Document
          </button>
        </Card>

        <Card className="space-y-4">
          <div>
            <p className="text-xs uppercase tracking-[0.22em] text-slate-500">Semantic Search</p>
            <h3 className="section-title mt-1">Inspect retrieval coverage</h3>
          </div>
          <div className="relative">
            <Search className="absolute left-4 top-3.5 h-4 w-4 text-slate-400" />
            <input
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              placeholder="Search for evaluation, retrieval, ownership..."
              className="w-full rounded-2xl border border-slate-200 bg-slate-50 py-3 pl-10 pr-4 text-sm outline-none focus:border-cyan-400"
            />
          </div>
          <div className="space-y-3">
            {searchResults.map((result) => (
              <div key={result.chunk_id} className="rounded-3xl border border-slate-200 bg-slate-50 p-4">
                <div className="flex items-center justify-between text-sm text-slate-600">
                  <span>{result.document_name}</span>
                  <span>{result.score.toFixed(2)}</span>
                </div>
                <p className="mt-2 text-sm leading-6 text-slate-700">{result.content}</p>
              </div>
            ))}
          </div>
        </Card>
      </div>

      <Card className="space-y-4">
        <div className="flex items-center justify-between">
          <div>
            <p className="text-xs uppercase tracking-[0.22em] text-slate-500">Indexed Documents</p>
            <h3 className="section-title mt-1">Current knowledge base</h3>
          </div>
          <div className="rounded-full bg-slate-100 px-3 py-2 text-sm text-slate-600">{documents.length} items</div>
        </div>

        <div className="grid gap-4 md:grid-cols-2">
          {documents.map((document) => (
            <div key={document.id} className="rounded-[28px] border border-slate-200 bg-white p-5">
              <div className="flex items-center justify-between">
                <h3 className="font-display text-lg font-semibold text-ink">{document.name}</h3>
                <span className="rounded-full bg-slate-100 px-3 py-1 text-xs text-slate-600">{document.kind}</span>
              </div>
              <p className="mt-3 text-sm leading-6 text-slate-600">{document.content_preview}</p>
              <div className="mt-4 text-xs uppercase tracking-[0.18em] text-slate-500">
                {document.chunk_count} chunks • {document.source}
              </div>
            </div>
          ))}
        </div>
      </Card>
    </div>
  );
}

