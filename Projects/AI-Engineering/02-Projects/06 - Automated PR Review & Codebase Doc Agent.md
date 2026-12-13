---
type: ai-project
sequence: 6
domain: "[[Software Engineering & Agents]]"
status: queued
difficulty: intermediate
stack:
  - Git
  - Python
  - Pytest
  - MCP
best_practices:
  - "[[Functional Verification]]"
  - "[[Git Prompt Versioning]]"
  - "[[Recoverable Error Handling]]"
reference_repos:
  - "[[system-prompts-and-models-of-ai-tools]]"
repo_url: ""
started:
completed:
---

# 06 - Automated PR Review & Codebase Doc Agent

## 1. Scope & Architecture
- **Core problem:** Inspect Git diffs for architectural drift and scope creep, execute unit tests to verify changes, and update documentation.
- **System pipeline:** Git Diff -> Context Loader -> Review & Doc Agent -> Real Test Suite Runner -> PR Report
- **Hard constraints:** Grade generated patches strictly by running real tests in a TDD loop rather than eyeballing output.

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
- [[Functional Verification]]
- [[Git Prompt Versioning]]
- [[Recoverable Error Handling]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
