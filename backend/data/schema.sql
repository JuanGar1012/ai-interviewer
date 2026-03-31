CREATE TABLE IF NOT EXISTS sessions (
  id INTEGER PRIMARY KEY,
  title VARCHAR(255) NOT NULL,
  mode VARCHAR(80) NOT NULL,
  role_track VARCHAR(80) NOT NULL,
  difficulty VARCHAR(40) NOT NULL DEFAULT 'standard',
  status VARCHAR(40) NOT NULL DEFAULT 'active',
  context_summary TEXT,
  summary TEXT,
  readiness_label VARCHAR(40),
  score_overall FLOAT,
  avg_technical_depth FLOAT,
  avg_clarity FLOAT,
  avg_relevance FLOAT,
  avg_seniority_signal FLOAT,
  metadata_json JSON,
  created_at DATETIME NOT NULL,
  updated_at DATETIME NOT NULL
);

CREATE TABLE IF NOT EXISTS interview_turns (
  id INTEGER PRIMARY KEY,
  session_id INTEGER NOT NULL REFERENCES sessions(id),
  question_index INTEGER NOT NULL,
  category VARCHAR(80) NOT NULL,
  question TEXT NOT NULL,
  answer TEXT,
  interviewer_notes TEXT,
  score_overall FLOAT,
  score_technical_depth FLOAT,
  score_clarity FLOAT,
  score_relevance FLOAT,
  score_seniority_signal FLOAT,
  evaluation_json JSON,
  recruiter_feedback_json JSON,
  alignment_feedback_json JSON,
  metadata_json JSON,
  created_at DATETIME NOT NULL,
  updated_at DATETIME NOT NULL
);

CREATE TABLE IF NOT EXISTS documents (
  id INTEGER PRIMARY KEY,
  name VARCHAR(255) NOT NULL,
  kind VARCHAR(80) NOT NULL,
  source VARCHAR(80) NOT NULL DEFAULT 'upload',
  status VARCHAR(40) NOT NULL DEFAULT 'indexed',
  content TEXT NOT NULL,
  metadata_json JSON,
  created_at DATETIME NOT NULL,
  updated_at DATETIME NOT NULL
);

CREATE TABLE IF NOT EXISTS document_chunks (
  id INTEGER PRIMARY KEY,
  document_id INTEGER NOT NULL REFERENCES documents(id),
  chunk_index INTEGER NOT NULL,
  content TEXT NOT NULL,
  metadata_json JSON
);

