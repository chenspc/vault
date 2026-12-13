---
type: ai-project
sequence: 11
domain: "[[Regulated Domains]]"
status: queued
difficulty: advanced
stack:
  - BioMistral 7B
  - PubMedBert
  - Qdrant
  - PEFT
  - LoRA
best_practices:
  - "[[Local Privacy & LoRA Fine-Tuning]]"
  - "[[Automated Evals]]"
  - "[[Hybrid Search & Reranking]]"
reference_repos:
  - "[[LLMs-from-scratch]]"
  - "[[rag_techniques]]"
repo_url: ""
started:
completed:
---

# 11 - Medical RAG & Domain Fine-Tune

## 1. Scope & Architecture
- **Core problem:** Benchmark domain-specific RAG against a LoRA fine-tuned model on de-identified medical literature.
- **System pipeline:** PubMed Corpus -> PubMedBert + Qdrant (RAG) vs. PEFT LoRA Fine-Tune -> Side-by-Side Safety & Accuracy Eval
- **Hard constraints:** Use strictly public/de-identified data (HIPAA-aware practices) and quantify exact safety/hallucination margins.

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
- [[Automated Evals]]
- [[Hybrid Search & Reranking]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
