# Agent Interview Lab

Agent Interview Lab is a local-first AI interview simulator for AI Engineer, Generative AI, Agentic AI, backend system design, and behavioral interview prep. It is designed as a portfolio-grade full-stack project that demonstrates multi-agent orchestration, local retrieval, structured evaluation, and production-style scaffolding without paid APIs or cloud dependencies.

## What It Shows

- Local-first AI product architecture with FastAPI, React, Tailwind, and SQLite
- Ollama-based multi-agent workflows with configurable model roles
- Retrieval over resumes, job descriptions, project notes, and interview stories
- Strict evaluator schemas with validation and graceful fallback handling
- Historical session analytics, export flows, and reusable orchestration logic

## Architecture Below

### Backend

`backend/app` is organized into modular layers:

- `api/`: FastAPI route handlers
- `core/`: configuration, database, logging
- `models/`: SQLAlchemy entities persisted to SQLite
- `schemas/`: Pydantic request/response models
- `services/`: Ollama access, orchestration, dashboard, seed logic
- `prompts/`: prompt templates separated from business logic
- `retrieval/`: chunking, embeddings, vector indexing, retrieval pipeline
- `evaluation/`: rubric definitions, strict parsing, evaluation orchestration
- `storage/`: repository layer for persistence boundaries
- `tests/`: unit tests for parsing and dashboard behavior

### Frontend

`frontend/src` contains a clean React + Tailwind app shell with:

- `Dashboard`
- `New Interview`
- `Active Session`
- `Session Review`
- `Documents / Knowledge Base`
- `Settings`

The UI emphasizes a professional internal-tool aesthetic with a strong sidebar, layered cards, trend panels, and focused interview review surfaces.

## Local Model Strategy

Each agent role is configured independently through environment variables:

- interviewer model
- evaluator model
- recruiter feedback model
- resume/job alignment model

The app logic only depends on the role name, so Ollama models can be swapped without changing application code.

## Scoring Rubric

The evaluator rubric scores answers across:

- technical correctness
- depth of reasoning
- system design thinking
- practical tradeoff awareness
- communication clarity
- role relevance
- evidence of ownership and production experience

The strict evaluator payload includes:

- `score_overall`
- `score_technical_depth`
- `score_clarity`
- `score_relevance`
- `score_seniority_signal`
- `strengths`
- `weaknesses`
- `follow_up_questions`
- `improved_answer`

## Repository Structure

```text
.
├── backend
│   ├── app
│   │   ├── api
│   │   ├── core
│   │   ├── evaluation
│   │   ├── models
│   │   ├── prompts
│   │   ├── retrieval
│   │   ├── schemas
│   │   ├── services
│   │   ├── storage
│   │   └── tests
│   └── data
├── docs
└── frontend
    └── src
```

## Setup

### 1. Prerequisites

- Python 3.11+
- Node.js 20+
- Ollama installed locally
- At least one Ollama chat model pulled locally

Recommended:

```bash
ollama pull llama3.1:8b
```

### 2. Environment

Copy `.env.example` to `.env` and adjust model names if needed.

### 3. Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -e .
uvicorn app.main:app --reload --port 8000
```

The backend seeds sample documents and sessions on first run when `ALLOW_DEMO_SEED=true`.

Raw SQLite DDL is also included at `backend/data/schema.sql`.

### 4. Frontend

```bash
cd frontend
copy .env.example .env
npm install
npm run dev
```

The frontend expects the API at `http://localhost:8000/api/v1`.

## How the MVP Works

1. Upload or paste a resume, job description, project notes, or interview stories.
2. The retrieval pipeline chunks documents, embeds them locally, and builds an in-process vector index.
3. Start an interview session by mode and role track.
4. The interviewer agent generates questions using session context and optional retrieved evidence.
5. After each answer, the evaluator agent returns strict JSON feedback, the recruiter agent adds communication guidance, and the alignment agent tailors messaging to the target role.
6. Sessions are persisted to SQLite for trend analytics and export.

## Retrieval Implementation Notes

- Primary embedding path: `sentence-transformers`
- Vector backend: numpy cosine similarity by default
- Optional FAISS support: enabled when installed and `USE_FAISS_IF_AVAILABLE=true`
- Retrieval is local-only and designed to work offline once dependencies and models are available

This default choice keeps Windows setup simpler while still preserving a clean retrieval abstraction.

## Export Support

- Markdown session reports
- JSON evaluation export
- printable session review layout in the frontend

## Implementation Plan

The scaffold is intentionally set up for incremental extension.

1. `Core MVP`
   Build mock interviews, local document ingestion, strict evaluation, persistence, and dashboard analytics.
2. `Hardening`
   Add auth if desired, richer file parsing, background jobs for large document indexing, and better test coverage.
3. `Interview Depth`
   Add interviewer personas, pushback mode, system design whiteboard assets, and rubric tuning.
4. `Multimodal Extension`
   Add voice input/output, filler-word analysis, and live speaking confidence signals.

More detailed delivery notes live in [docs/implementation-plan.md](docs/implementation-plan.md).

## Notes for Interview Demos

This project is designed to be easy to explain:

- clean separation between prompting, orchestration, retrieval, and persistence
- strict structured output validation
- local-first stack with no paid API dependency
- configurable agent roles and reusable evaluation primitives
