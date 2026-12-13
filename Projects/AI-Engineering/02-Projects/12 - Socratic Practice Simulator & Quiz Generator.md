---
type: ai-project
sequence: 12
domain: "[[Regulated Domains]]"
status: queued
difficulty: beginner
stack:
  - Python
  - Pydantic
best_practices:
  - "[[Pedagogy-First Constraints]]"
  - "[[Structured Outputs]]"
  - "[[Automated Evals]]"
reference_repos:
  - "[[generative-ai-for-beginners]]"
repo_url: ""
started:
completed:
---

# 12 - Socratic Practice Simulator & Quiz Generator

## 1. Scope & Architecture
- **Core problem:** Build a tutor that guides learners through a target learning outcome with hints and structured quizzes without giving away answers.
- **System pipeline:** Learning Objective -> Constrained Socratic Prompt -> Hint/Quiz Schema -> Red-Team Eval
- **Hard constraints:** Red-team against students trying to extract direct answers; validate every quiz item via Pydantic.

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
- [[Pedagogy-First Constraints]]
- [[Structured Outputs]]
- [[Automated Evals]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
