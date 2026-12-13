---
type: ai-project
sequence: 14
domain: "[[Production LLMOps]]"
status: queued
difficulty: advanced
stack:
  - Python
  - Langfuse
  - Portkey
  - Redis
best_practices:
  - "[[Prompt Injection Defense & Cost Routing]]"
  - "[[LLM Telemetry]]"
  - "[[Git Prompt Versioning]]"
reference_repos:
  - "[[llm-zoomcamp]]"
  - "[[learn-agentic-ai]]"
repo_url: ""
started:
completed:
---

# 14 - Cost-Aware LLM Router with Caching & Tracing

## 1. Scope & Architecture
- **Core problem:** Route simple tasks to fast, cheap models and complex reasoning to frontier models, backed by caching and full cost tracing.
- **System pipeline:** Request -> Cache Lookup -> Complexity Classifier -> Tiered Model Router -> Tracing & Spend Alerts
- **Hard constraints:** Track cost per request, cache hit rate, and stage latency; enforce hard provider spend limits.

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
- [[Prompt Injection Defense & Cost Routing]]
- [[LLM Telemetry]]
- [[Git Prompt Versioning]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
