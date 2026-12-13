---
type: ai-project
sequence: 10
domain: "[[Regulated Domains]]"
status: queued
difficulty: intermediate
stack:
  - Ollama
  - Python
  - Qdrant
  - Pydantic
best_practices:
  - "[[Local Privacy & LoRA Fine-Tuning]]"
  - "[[Structured Outputs]]"
  - "[[Hybrid Search & Reranking]]"
reference_repos:
  - "[[rag_techniques]]"
repo_url: ""
started:
completed:
---

# 10 - Contract Clause Comparator & Risk Reviewer

## 1. Scope & Architecture
- **Core problem:** Compare contract clauses against a standard playbook locally and flag risk deviations for a human review queue.
- **System pipeline:** Contract PDF -> Clause Splitter -> Local Embeddings + Ollama LLM -> Risk Diff Table -> Human Review Queue
- **Hard constraints:** 100% local inference for confidentiality, role-based access design, and human-in-the-loop sign-off.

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
- [[Local Privacy & LoRA Fine-Tuning]]
- [[Structured Outputs]]
- [[Hybrid Search & Reranking]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
