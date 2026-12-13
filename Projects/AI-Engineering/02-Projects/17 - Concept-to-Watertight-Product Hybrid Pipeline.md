---
type: ai-project
sequence: 17
domain: "[[3D Printing & Hardware Prototyping]]"
status: queued
difficulty: advanced
stack:
  - Python
  - TRELLIS.2
  - trimesh
  - manifold3d
  - build123d
best_practices:
  - "[[Hybrid Organic-Mesh & Precision-CAD]]"
  - "[[Parametric Code-CAD & B-Rep Export]]"
  - "[[Automated Evals]]"
reference_repos:
  - "[[TRELLIS.2]]"
  - "[[mcp-build123d]]"
repo_url: ""
started:
completed:
---

# 17 - Concept-to-Watertight-Product Hybrid Pipeline

## 1. Scope & Architecture
- **Core problem:** Generate organic product forms (ergonomic handles, enclosures, sculpted casings) from a sketch or reference photo using MIT-licensed TRELLIS.2, auto-repair them into watertight manifolds, and boolean-combine them with precision build123d screw bosses, PCB standoffs, and snap-fits.
- **System pipeline:** Sketch/Photo -> TRELLIS.2 Mesh -> Manifold Watertight Repair & Scale -> Boolean Merge with build123d Mechanical Core -> Multi-Material 3MF
- **Hard constraints:** Strictly verify watertight/manifold status (`is_watertight == True`), minimum wall thickness >= 2x nozzle width, and permissive commercial licensing (prefer MIT TRELLIS.2 over region-restricted weights).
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
- [[Hybrid Organic-Mesh & Precision-CAD]]
- [[Parametric Code-CAD & B-Rep Export]]
- [[Automated Evals]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
