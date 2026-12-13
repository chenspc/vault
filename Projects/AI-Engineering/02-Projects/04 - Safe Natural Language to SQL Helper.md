---
type: ai-project
sequence: 4
domain: "[[Data Analytics & Finance]]"
status: queued
difficulty: intermediate
stack:
  - Python
  - SQLite
  - PostgreSQL
  - Pydantic
best_practices:
  - "[[Read-Only Sandboxing]]"
  - "[[Structured Outputs]]"
  - "[[Automated Evals]]"
reference_repos:
  - "[[awesome-llm-apps]]"
  - "[[llm-zoomcamp]]"
repo_url: ""
started:
completed:
---

# 04 - Safe Natural Language to SQL Helper

## 1. Scope & Architecture
- **Core problem:** Translate plain-English analytics questions into safe SQL queries executed against a read-only database and summarize results.
- **System pipeline:** Question + Schema -> SQL Generation -> Read-Only Validator -> Sandboxed DB Execution -> Summary
- **Hard constraints:** Strictly read-only DB credentials, query timeout, row limit, and execution-based accuracy tests against reference answers.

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
- [[Read-Only Sandboxing]]
- [[Structured Outputs]]
- [[Automated Evals]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
