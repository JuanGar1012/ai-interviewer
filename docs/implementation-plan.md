# Implementation Plan

## Phase 1

- Stand up FastAPI routes, SQLite persistence, and Ollama service primitives
- Build typed interview/session/document contracts
- Seed demo data so the app feels alive immediately

## Phase 2

- Add document ingestion and local retrieval with chunking + vector search
- Add evaluator parsing with fallback handling for malformed model output
- Add recruiter and answer-alignment feedback layers

## Phase 3

- Build a polished React shell with role-based interview setup
- Add active session workflow, dashboard trends, and review surfaces
- Add export flows and settings controls

## Phase 4

- Expand unit tests around parsing, aggregation, and orchestration
- Add richer file ingestion and background indexing
- Add harder interviewer personas and answer comparison workflows

