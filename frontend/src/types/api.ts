export type InterviewMode =
  | "quick_mock"
  | "full_session"
  | "behavioral"
  | "system_design"
  | "resume_based"
  | "job_based";

export type RoleTrack =
  | "ai_engineer"
  | "generative_ai"
  | "agentic_ai"
  | "backend_system_design"
  | "behavioral";

export interface KPIBlock {
  label: string;
  value: string;
  delta?: string | null;
}

export interface TrendPoint {
  label: string;
  score: number;
}

export interface DashboardTheme {
  label: string;
  count: number;
}

export interface DashboardResponse {
  kpis: KPIBlock[];
  score_trend: TrendPoint[];
  weakness_themes: DashboardTheme[];
  strength_themes: DashboardTheme[];
  category_breakdown: DashboardTheme[];
  readiness_indicator: string;
}

export interface DocumentRecord {
  id: number;
  name: string;
  kind: string;
  source: string;
  status: string;
  content_preview: string;
  chunk_count: number;
  created_at: string;
  metadata: Record<string, unknown>;
}

export interface SearchResult {
  document_id: number;
  document_name: string;
  kind: string;
  chunk_id: number;
  score: number;
  content: string;
}

export interface EvaluatorFeedback {
  score_overall: number;
  score_technical_depth: number;
  score_clarity: number;
  score_relevance: number;
  score_seniority_signal: number;
  strengths: string[];
  weaknesses: string[];
  follow_up_questions: string[];
  improved_answer: string;
  theme_tags: string[];
  malformed_output?: boolean;
}

export interface RecruiterFeedback {
  communication_score: number;
  confidence_score: number;
  hiring_signal: "weak" | "mixed" | "strong";
  recruiter_summary: string;
  communication_tips: string[];
}

export interface AlignmentFeedback {
  fit_score: number;
  matched_requirements: string[];
  missing_signals: string[];
  answer_reframing: string;
}

export interface InterviewTurn {
  id: number;
  question_index: number;
  category: string;
  question: string;
  answer?: string | null;
  interviewer_notes?: string | null;
  evaluation?: EvaluatorFeedback | null;
  recruiter_feedback?: RecruiterFeedback | null;
  alignment_feedback?: AlignmentFeedback | null;
  created_at: string;
}

export interface SessionSummary {
  id: number;
  title: string;
  mode: InterviewMode;
  role_track: RoleTrack;
  difficulty: string;
  status: string;
  score_overall?: number | null;
  readiness_label?: string | null;
  created_at: string;
  updated_at: string;
  turn_count: number;
}

export interface SessionDetail extends SessionSummary {
  summary?: string | null;
  context_summary?: string | null;
  metadata: Record<string, unknown>;
  turns: InterviewTurn[];
}

export interface InterviewQuestionResponse {
  session_id: number;
  turn_id: number;
  question_index: number;
  category: string;
  question: string;
  interviewer_notes?: string | null;
}

export interface SubmitAnswerResponse {
  session: SessionDetail;
  evaluation: EvaluatorFeedback;
  recruiter_feedback: RecruiterFeedback;
  alignment_feedback?: AlignmentFeedback | null;
  next_question?: InterviewQuestionResponse | null;
}

export interface RuntimeSettings {
  app_name: string;
  environment: string;
  ollama_base_url: string;
  interviewer_model: string;
  evaluator_model: string;
  recruiter_model: string;
  alignment_model: string;
  embeddings_model: string;
  retrieval_top_k: number;
  use_faiss_if_available: boolean;
}
