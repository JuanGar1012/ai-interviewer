import type { DashboardResponse, DocumentRecord, RuntimeSettings, SearchResult, SessionDetail, SessionSummary } from "../types/api";

export const demoDashboard: DashboardResponse = {
  kpis: [
    { label: "Sessions", value: "6" },
    { label: "Questions Answered", value: "28" },
    { label: "Average Score", value: "7.2/10" },
    { label: "Readiness", value: "Interview-ready" },
  ],
  score_trend: [
    { label: "03/18", score: 5.9 },
    { label: "03/21", score: 6.4 },
    { label: "03/24", score: 6.8 },
    { label: "03/27", score: 7.1 },
    { label: "03/30", score: 7.6 },
  ],
  weakness_themes: [
    { label: "Metrics specificity", count: 4 },
    { label: "Tradeoff depth", count: 3 },
    { label: "Failure handling", count: 3 },
  ],
  strength_themes: [
    { label: "Clear architecture framing", count: 5 },
    { label: "Good production instincts", count: 4 },
    { label: "Strong retrieval understanding", count: 4 },
  ],
  category_breakdown: [
    { label: "rag", count: 8 },
    { label: "agents", count: 6 },
    { label: "system design", count: 5 },
    { label: "behavioral", count: 4 },
  ],
  readiness_indicator: "Interview-ready",
};

export const demoDocuments: DocumentRecord[] = [
  {
    id: 1,
    name: "Sample Resume",
    kind: "resume",
    source: "seed",
    status: "indexed",
    content_preview: "Senior software engineer focused on AI product infrastructure, retrieval pipelines, agent workflows, and production reliability.",
    chunk_count: 3,
    created_at: new Date().toISOString(),
    metadata: {},
  },
  {
    id: 2,
    name: "Target AI Engineer JD",
    kind: "job_description",
    source: "seed",
    status: "indexed",
    content_preview: "We are hiring an AI Engineer to build retrieval-augmented generation systems, internal agent tooling, and production evaluation pipelines.",
    chunk_count: 2,
    created_at: new Date().toISOString(),
    metadata: {},
  },
];

export const demoSearchResults: SearchResult[] = [
  {
    document_id: 2,
    document_name: "Target AI Engineer JD",
    kind: "job_description",
    chunk_id: 21,
    score: 0.82,
    content: "We are hiring an AI Engineer to build retrieval-augmented generation systems, internal agent tooling, and production evaluation pipelines.",
  },
];

export const demoSessions: SessionSummary[] = [
  {
    id: 1,
    title: "Seed AI Engineer Mock",
    mode: "quick_mock",
    role_track: "ai_engineer",
    difficulty: "standard",
    status: "active",
    score_overall: 7.4,
    readiness_label: "Near ready",
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString(),
    turn_count: 2,
  },
  {
    id: 2,
    title: "Behavioral Leadership Round",
    mode: "behavioral",
    role_track: "behavioral",
    difficulty: "hard",
    status: "completed",
    score_overall: 6.8,
    readiness_label: "Developing",
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString(),
    turn_count: 4,
  },
];

export const demoSessionDetail: SessionDetail = {
  ...demoSessions[0],
  summary: "Solid production instincts, but the answer needs stronger metrics and sharper decision framing.",
  context_summary: "Focus on production LLM systems, retrieval, and evaluation.",
  metadata: {},
  turns: [
    {
      id: 101,
      question_index: 1,
      category: "rag",
      question: "How would you evaluate a local-first RAG assistant for internal developers?",
      answer: "I would separate retrieval quality from generation quality, then track latency, citation faithfulness, and escalation accuracy.",
      interviewer_notes: "A strong answer should cover eval datasets, offline evals, and rollout safety.",
      created_at: new Date().toISOString(),
      evaluation: {
        score_overall: 7.4,
        score_technical_depth: 7.6,
        score_clarity: 7.8,
        score_relevance: 7.2,
        score_seniority_signal: 7.0,
        strengths: ["Strong separation of retrieval and generation metrics", "Good production framing"],
        weaknesses: ["Could mention dataset creation and regression testing"],
        follow_up_questions: ["How would you monitor hallucination regressions after launch?"],
        improved_answer: "I would define a labeled eval set, score retrieval recall and answer faithfulness separately, then add latency and user-resolution metrics for production.",
        theme_tags: ["rag", "evaluation"],
      },
      recruiter_feedback: {
        communication_score: 7.6,
        confidence_score: 7.0,
        hiring_signal: "strong",
        recruiter_summary: "The answer sounds credible and practical, though one concrete metric would make it stronger.",
        communication_tips: ["Lead with the framework, then add one real result."],
      },
      alignment_feedback: {
        fit_score: 7.8,
        matched_requirements: ["evaluation pipelines", "retrieval systems"],
        missing_signals: ["Need a clearer ownership story"],
        answer_reframing: "Anchor the answer in a shipped internal tool and state the metrics you owned.",
      },
    },
  ],
};

export const demoSettings: RuntimeSettings = {
  app_name: "Agent Interview Lab",
  environment: "development",
  ollama_base_url: "http://localhost:11434",
  interviewer_model: "llama3.1:8b",
  evaluator_model: "llama3.1:8b",
  recruiter_model: "llama3.1:8b",
  alignment_model: "llama3.1:8b",
  embeddings_model: "sentence-transformers/all-MiniLM-L6-v2",
  retrieval_top_k: 5,
  use_faiss_if_available: false,
};

