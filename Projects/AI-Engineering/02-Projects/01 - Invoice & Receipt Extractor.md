---
type: ai-project
sequence: 1
domain: "[[Data Analytics & Finance]]"
status: queued
difficulty: beginner
stack:
  - Python
  - Pydantic
  - PaddleOCR
  - Langfuse
best_practices:
  - "[[Structured Outputs]]"
  - "[[Git Prompt Versioning]]"
  - "[[LLM Telemetry]]"
reference_repos:
  - "[[awesome-llm-apps]]"
repo_url: ""
started:
completed:
---

# 01 - Invoice & Receipt Extractor

## 1. Scope & Architecture
- **Core problem:** Extract line items, dates, tax, and totals from rotated scans and multi-column PDFs into validated JSON/CSV.
- **System pipeline:** PDF/Image -> OCR / Vision LLM -> Pydantic schema validation -> Failure log / JSON-CSV export
- **Hard constraints:** Zero unvalidated free-text output; log token count, latency, and cost per document in Langfuse.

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
- [[Structured Outputs]]
- [[Git Prompt Versioning]]
- [[LLM Telemetry]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
