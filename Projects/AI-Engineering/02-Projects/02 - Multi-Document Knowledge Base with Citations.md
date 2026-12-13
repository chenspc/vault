---
type: ai-project
sequence: 2
domain: "[[Knowledge Work & RAG]]"
status: queued
difficulty: beginner
stack:
  - Python
  - Chroma
  - Qdrant
  - pgvector
best_practices:
  - "[[Automated Evals]]"
  - "[[Git Prompt Versioning]]"
reference_repos:
  - "[[rag_techniques]]"
  - "[[generative-ai-for-beginners]]"
repo_url: ""
started:
completed:
---

# 02 - Multi-Document Knowledge Base with Citations

## 1. Scope & Architecture
- **Core problem:** Ingest PDFs and internal notes into a vector store and answer questions with exact source passage citations.
- **System pipeline:** Documents -> Chunker -> Embeddings -> Vector DB -> Grounded Prompt -> Cited Answer
- **Hard constraints:** Every claim must point to an indexed source chunk; return 'not found' when evidence is absent.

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
- [[Automated Evals]]
- [[Git Prompt Versioning]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
