---
type: ai-project
sequence: 9
domain: "[[Multimodal & Voice]]"
status: queued
difficulty: intermediate
stack:
  - ComfyUI
  - FLUX.1 schnell
  - rembg
  - Python
best_practices:
  - "[[Git Prompt Versioning]]"
  - "[[Structured Outputs]]"
reference_repos:
  - "[[learnopencv]]"
repo_url: ""
started:
completed:
---

# 09 - Reusable Visual Asset Pipeline

## 1. Scope & Architecture
- **Core problem:** Turn ad-hoc image generation into a deterministic, batch-runnable asset generation, upscaling, and background-removal workflow.
- **System pipeline:** Batch Spec -> ComfyUI Node Graph (FLUX.1 schnell) -> Upscaler -> rembg -> Exported Asset Pack
- **Hard constraints:** Use permissively licensed models, fixed seeds/configs in Git, and reproducible batch outputs.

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
- [[Git Prompt Versioning]]
- [[Structured Outputs]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
