# Agentic AI Project Notes

Project: local support triage assistant for an enterprise engineering team.

## Design Notes

- documents were chunked with overlap and stored for local semantic retrieval
- orchestration layer handled routing, refusal checks, tool access, and evaluator scoring
- latency budget required smaller local models for routing and larger models only for synthesis
- evaluation covered answer correctness, citation faithfulness, and escalation accuracy
- rollout used shadow mode before limited launch
