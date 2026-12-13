---
type: ai-project
sequence: 18
domain: "[[3D Printing & Hardware Prototyping]]"
status: queued
difficulty: intermediate
stack:
  - Python
  - VLM
  - Bambu Studio CLI
  - Git
  - Pydantic
best_practices:
  - "[[Closed-Loop Physical Feedback]]"
  - "[[Structured Outputs]]"
  - "[[Git Prompt Versioning]]"
reference_repos:
  - "[[BambuForge]]"
  - "[[awesome-bambu-lab]]"
repo_url: ""
started:
completed:
---

# 18 - Closed-Loop Tolerance & Design Refinement Assistant

## 1. Scope & Architecture
- **Core problem:** Build a hardware iteration agent that generates material-specific H2C tolerance coupons, ingests your caliper measurements and close-up defect photos after a test print, and automatically patches both your build123d parameters and [[Bambu Lab H2C Profile & Tolerances]].
- **System pipeline:** Test Print -> Caliper Measurements + Macro Photo -> VLM Defect Classifier + Delta Calculator -> Parametric Patch + Updated Tolerance Memory -> Next Print Revision
- **Hard constraints:** Every design tweak must be traceable to a measured physical delta or observed print defect in a versioned Print Iteration Log — no blind guessing across revisions.
- **Printer profile:** [[Bambu Lab H2C Profile & Tolerances]]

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
- [[Closed-Loop Physical Feedback]]
- [[Structured Outputs]]
- [[Git Prompt Versioning]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
