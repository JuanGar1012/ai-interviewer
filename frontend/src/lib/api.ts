import { demoDashboard, demoDocuments, demoSearchResults, demoSessionDetail, demoSessions, demoSettings } from "./demoData";
import type {
  DashboardResponse,
  DocumentRecord,
  InterviewMode,
  InterviewQuestionResponse,
  RuntimeSettings,
  SearchResult,
  SessionDetail,
  SessionSummary,
  SubmitAnswerResponse,
} from "../types/api";

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api/v1";

async function requestJson<T>(path: string, init?: RequestInit, fallback?: T): Promise<T> {
  try {
    const response = await fetch(`${API_BASE}${path}`, {
      headers: {
        "Content-Type": "application/json",
      },
      ...init,
    });
    if (!response.ok) {
      throw new Error(`Request failed: ${response.status}`);
    }
    return (await response.json()) as T;
  } catch {
    if (fallback !== undefined) return fallback;
    throw new Error(`Failed to load ${path}`);
  }
}

export const api = {
  dashboard: () => requestJson<DashboardResponse>("/dashboard", undefined, demoDashboard),
  sessions: () => requestJson<SessionSummary[]>("/sessions", undefined, demoSessions),
  session: (sessionId: number) =>
    requestJson<SessionDetail>(`/sessions/${sessionId}`, undefined, {
      ...demoSessionDetail,
      id: sessionId,
    }),
  documents: () => requestJson<DocumentRecord[]>("/documents", undefined, demoDocuments),
  searchDocuments: (query: string) =>
    requestJson<SearchResult[]>("/documents/search", {
      method: "POST",
      body: JSON.stringify({ query, top_k: 5 }),
    }, demoSearchResults),
  runtimeSettings: () => requestJson<RuntimeSettings>("/settings/runtime", undefined, demoSettings),
  startInterview: (payload: {
    title?: string;
    mode: InterviewMode;
    role_track: string;
    difficulty: string;
    candidate_focus?: string;
  }) =>
    requestJson<InterviewQuestionResponse>("/interviews/start", {
      method: "POST",
      body: JSON.stringify(payload),
    }, {
      session_id: 1,
      turn_id: 101,
      question_index: 1,
      category: "rag",
      question: "How would you design a local-first evaluation pipeline for an AI engineer interview simulator?",
      interviewer_notes: "A strong answer should cover architecture, evaluation quality, and operational tradeoffs.",
    }),
  submitAnswer: (sessionId: number, answer: string) =>
    requestJson<SubmitAnswerResponse>(`/interviews/${sessionId}/answer`, {
      method: "POST",
      body: JSON.stringify({ answer, use_alignment_context: true }),
    }, {
      session: demoSessionDetail,
      evaluation: demoSessionDetail.turns[0].evaluation!,
      recruiter_feedback: demoSessionDetail.turns[0].recruiter_feedback!,
      alignment_feedback: demoSessionDetail.turns[0].alignment_feedback!,
      next_question: {
        session_id: sessionId,
        turn_id: 102,
        question_index: 2,
        category: "agents",
        question: "When would you separate routing, retrieval, and evaluation into different agent-like components?",
        interviewer_notes: "Address modularity, latency, and failure isolation.",
      },
    }),
  createDocument: (payload: { name: string; kind: string; content: string }) =>
    requestJson<DocumentRecord>("/documents", {
      method: "POST",
      body: JSON.stringify(payload),
    }, {
      ...demoDocuments[0],
      id: Date.now(),
      name: payload.name,
      kind: payload.kind,
      content_preview: payload.content.slice(0, 180),
    }),
};

