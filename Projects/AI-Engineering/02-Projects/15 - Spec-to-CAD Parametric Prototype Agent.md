---
type: ai-project
sequence: 15
domain: "[[3D Printing & Hardware Prototyping]]"
status: queued
difficulty: intermediate
stack:
  - Python
  - build123d
  - MCP
  - VLM
  - STEP
best_practices:
  - "[[Parametric Code-CAD & B-Rep Export]]"
  - "[[VLM Visual Geometry Critique]]"
  - "[[Stateless MCP Tool Design]]"
reference_repos:
  - "[[mcp-build123d]]"
  - "[[BambuForge]]"
repo_url: ""
started:
completed:
---

# 15 - Spec-to-CAD Parametric Prototype Agent

## 1. Scope & Architecture
- **Core problem:** Turn a structured product spec (dimensions, mounting holes, wall thickness, H2C tolerances) into exact parametric build123d code, render multi-angle views, and run an automated VLM geometry review loop before exporting STEP.
- **System pipeline:** Design Spec + [[Bambu Lab H2C Profile & Tolerances]] -> build123d MCP Server -> Interference/Mass Checks + 6-View Render -> VLM Reviewer -> Verified ISO STEP
- **Hard constraints:** Never export unverified geometry; assert bounding box <= 300x320x325 mm, zero unintended self-intersections, and exact hole diameters via kernel queries before slicing.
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
- [[Parametric Code-CAD & B-Rep Export]]
- [[VLM Visual Geometry Critique]]
- [[Stateless MCP Tool Design]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
