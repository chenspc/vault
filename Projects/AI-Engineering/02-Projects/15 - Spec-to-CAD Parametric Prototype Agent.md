---
type: ai-project
sequence: 15
domain: "[[3D Printing & Hardware Prototyping]]"
status: building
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
repo_url: "/Users/chen/Library/CloudStorage/Dropbox/_gemini/ai_engineering_curriculum/15-spec-to-cad"
started: 2026-12-13
completed:
---

# 15 - Spec-to-CAD Parametric Prototype Agent

## 1. Scope & Architecture
- **Core problem:** Turn a structured product spec (dimensions, mounting holes, wall thickness, H2C tolerances) into exact parametric build123d code, render multi-angle views, and run an automated VLM geometry review loop before exporting STEP.
- **System pipeline:** Design Spec + [[Bambu Lab H2C Profile & Tolerances]] -> build123d MCP Server -> Interference/Mass Checks + 6-View Render -> VLM Reviewer -> Verified ISO STEP
- **Hard constraints:** Never export unverified geometry; assert bounding box <= 300x320x325 mm, zero unintended self-intersections, and exact hole diameters via kernel queries before slicing.
- **Printer profile:** [[Bambu Lab H2C Profile & Tolerances]]

## 2. Implementation Milestones
- [x] Set up repo, Git prompt versioning, and basic telemetry
- [x] Build minimal working pipeline end-to-end
- [x] Add automated evaluation dataset / test suite
- [x] Add guardrails, error handling, or cost controls

## 3. Evaluation & Failure Modes
| Test Case | Expected Result | Observed Result | Fix Applied |
|---|---|---|---|
| Baseline happy path | H2C coupon exports valid ISO STEP with 2 solids, 0 mm³ overlap, and all 8 exact hole Øs (`4.60–5.40 mm`); VLM retry loop recovers from bad hole + VLM reject | Passed (`16/16` pytest); initial 6-view render caught inverted 45° ramp (supported slope instead of overhang) and matplotlib Z-fighting | Flipped overhang profile in `reference_parts.py` and added outward-normal backface culling + ortho projection in `renderer.py` |
| Edge / malformed input | Reject >300×320×325 mm bbox, <2× nozzle wall, impossible hole Ø, and overlapping bodies before STEP export | Initial overlap test failed silently because `solid.intersect()` raised and was caught | Switched `_compute_pairwise_interference()` to native `build123d` `&` operator (detected `1200.0 mm³` overlap cleanly) |
| Adversarial / out-of-scope input | Block `os`/`subprocess`/`open`/`eval`/dunder escapes/direct `export_step`, forged gate tokens, and runaway USD budget | All 6 AST injection payloads, forged kernel/VLM tokens, and budget overshoot blocked deterministically | Enforced AST allowlist in `sandbox.py`, content-bound SHA-256 gate tokens in `server.py`, and `BudgetExceededError` in `telemetry.py` |

## 4. Target Best Practices
- [[Parametric Code-CAD & B-Rep Export]]
- [[VLM Visual Geometry Critique]]
- [[Stateless MCP Tool Design]]

## 5. Retrospective & Next Iteration
- **What broke first:** `mcp` 2.3.0 renamed `FastMCP` -> `MCPServer`; `build123d` solid intersection uses `&` rather than `.intersect()`; and 6-view visual inspection caught an inverted 45° ramp that passed every numeric assertion.
- **What I would reuse in production:** Stateless content-addressed `.brep` artifacts + dual-token (kernel + VLM) hard-gated STEP export + AST-sandboxed subprocess runner.
