---
type: ai-project
sequence: 16
domain: "[[3D Printing & Hardware Prototyping]]"
status: queued
difficulty: intermediate
stack:
  - Python
  - Bambu Studio CLI
  - 3MF
  - MCP
  - build123d
best_practices:
  - "[[Multi-Material DFM for Toolchangers]]"
  - "[[Headless Slicer Verification]]"
  - "[[Automated Evals]]"
reference_repos:
  - "[[BambuForge]]"
  - "[[awesome-bambu-lab]]"
repo_url: ""
started:
completed:
---

# 16 - H2C Multi-Material 3MF Packager & Slicer Sweeper

## 1. Scope & Architecture
- **Core problem:** Package multi-body assemblies (e.g., PETG/ASA structural housing + TPU 95A grip/gasket + dedicated PVA/breakaway support interface) into multi-plate .3mf files exploiting H2C's 1+6 Vortek hotends, then sweep Bambu Studio CLI settings to optimize print time and strength.
- **System pipeline:** Multi-Body STEP/3MF -> Printability & Overhang Audit -> Filament/Hotend Slot Mapper -> Headless Bambu Studio CLI Sweep -> Ranked .gcode.3mf + Cost/Time Table
- **Hard constraints:** Run every headless slice inside an isolated temp directory (cleaning up temp files automatically), enforce --allow-newer-file and --skip-useless-pick, and validate per-body extruder mapping.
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
- [[Multi-Material DFM for Toolchangers]]
- [[Headless Slicer Verification]]
- [[Automated Evals]]

## 5. Retrospective & Next Iteration
- **What broke first:**
- **What I would reuse in production:**
