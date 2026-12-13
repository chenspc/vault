---
type: ai-project
sequence: 13
domain: "[[Production LLMOps]]"
status: queued
difficulty: intermediate
stack:
  - Python
  - Ragas
  - Langfuse
  - Pytest
best_practices:
  - "[[Automated Evals]]"
  - "[[Prompt Injection Defense & Cost Routing]]"
  - "[[LLM Telemetry]]"
reference_repos:
  - "[[llm-zoomcamp]]"
repo_url: ""
started:
completed:
---

# 13 - Evaluation Harness & Guardrails Layer

## 1. Scope & Architecture
- **Core problem:** Wrap an earlier project in an automated test harness (deterministic + semantic + LLM-as-judge) plus input/output guardrails.
- **System pipeline:** Input Guardrail -> Target AI App -> Output Policy/PII Check -> Automated Eval Suite
- **Hard constraints:** Separate instructions from untrusted retrieved data; fail CI when eval scores regress below threshold.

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
- [[Prompt Injection Defense & Cost Routing]]
- [[LLM Telemetry]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
