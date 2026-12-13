---
type: ai-project
sequence: 5
domain: "[[Software Engineering & Agents]]"
status: queued
difficulty: intermediate
stack:
  - TypeScript
  - Python
  - MCP
best_practices:
  - "[[Stateless MCP Tool Design]]"
  - "[[Recoverable Error Handling]]"
  - "[[Read-Only Sandboxing]]"
reference_repos:
  - "[[system-prompts-and-models-of-ai-tools]]"
  - "[[learn-agentic-ai]]"
repo_url: ""
started:
completed:
---

# 05 - Custom MCP Server & Tool-Using Agent

## 1. Scope & Architecture
- **Core problem:** Build a stateless Model Context Protocol (MCP) server exposing validated read/write tools to a coding or workflow agent.
- **System pipeline:** Agent -> MCP Client -> Stateless MCP Server (Schema Validation + User-Bound State Handles) -> Tool Result
- **Hard constraints:** Keep server stateless; return validation errors as isError: true with actionable recovery hints instead of protocol crashes.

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
- [[Stateless MCP Tool Design]]
- [[Recoverable Error Handling]]
- [[Read-Only Sandboxing]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
