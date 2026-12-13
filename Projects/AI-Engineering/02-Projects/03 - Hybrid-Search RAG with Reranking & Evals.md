---
type: ai-project
sequence: 3
domain: "[[Knowledge Work & RAG]]"
status: queued
difficulty: intermediate
stack:
  - Python
  - BM25
  - Qdrant
  - Cross-Encoder
  - Ragas
  - Langfuse
best_practices:
  - "[[Hybrid Search & Reranking]]"
  - "[[Automated Evals]]"
  - "[[LLM Telemetry]]"
reference_repos:
  - "[[rag_techniques]]"
  - "[[llm-zoomcamp]]"
repo_url: ""
started:
completed:
---

# 03 - Hybrid-Search RAG with Reranking & Evals

## 1. Scope & Architecture
- **Core problem:** Upgrade baseline RAG with BM25 + vector hybrid search, cross-encoder reranking, and automated Ragas faithfulness/relevance scoring.
- **System pipeline:** Query -> BM25 + Vector Retrieval -> Reciprocal Rank Fusion -> Cross-Encoder Rerank -> LLM -> Ragas Eval
- **Hard constraints:** Measure retrieval recall separately from generation faithfulness on a versioned benchmark set.

## 2. Implementation Milestones
- [ ] Set up repo, Git prompt versioning, and basic telemetry
- [ ] Build minimal working pipeline end-to-end
- [ ] Add automated evaluation dataset / test suite
- [ ] Add guardrails, error handling, or cost controls

## 3. Evaluation & Failure Modes
| Test Case | Expected Result | Observed Result | Fix Applied |
|---|---|---|---|
| Baseline happy path | | | |
| Edge / malformed input | | | |
| Adversarial / out-of-scope input | | | |

## 4. Target Best Practices
- [[Hybrid Search & Reranking]]
- [[Automated Evals]]
- [[LLM Telemetry]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
