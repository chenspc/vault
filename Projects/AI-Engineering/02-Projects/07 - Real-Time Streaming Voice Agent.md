---
type: ai-project
sequence: 7
domain: "[[Multimodal & Voice]]"
status: queued
difficulty: advanced
stack:
  - Python
  - LiveKit Agents
  - Pipecat
  - WebRTC
  - STT
  - TTS
best_practices:
  - "[[Streaming Pipeline Latency]]"
  - "[[Recoverable Error Handling]]"
reference_repos:
  - "[[awesome-llm-apps]]"
repo_url: ""
started:
completed:
---

# 07 - Real-Time Streaming Voice Agent

## 1. Scope & Architecture
- **Core problem:** Build a low-latency appointment booking or support voice agent with barge-in handling and function calling.
- **System pipeline:** Audio In -> Streaming STT -> LLM (Tool Calls) -> Sentence Aggregator -> Streaming TTS -> Audio Out
- **Hard constraints:** Minimize time-to-first-audio (TTFA), keep providers swappable, and test turn-taking on noisy recordings.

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
- [[Streaming Pipeline Latency]]
- [[Recoverable Error Handling]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
