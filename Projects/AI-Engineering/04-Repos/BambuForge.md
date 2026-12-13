---
type: ai-repo
url: "https://github.com/mlgitdev/BambuForge"
focus: "Autonomous CAD-to-Bambu-Studio agent workflow"
status: reviewed
---

# BambuForge

- **GitHub:** https://github.com/mlgitdev/BambuForge
- **Focus Area:** Autonomous CAD-to-Bambu-Studio agent workflow
- **Why Replicate:** Specification-driven design with AGENTS.md, calibrated tolerances, multi-plate/multi-color .3mf packaging, and overhang auditing.

## Patterns Worth Borrowing
- **Pre-Design Profile Loading:** Always inject calibrated printer limits and fit tables (our [[Bambu Lab H2C Profile & Tolerances]]) into the CAD author prompt before code synthesis.
- **Dataclass-Driven Parametric Scripts:** Represent part dimensions and tolerances as an explicit parameter dataclass/dict at the top of every `build123d` file so revisions are clean, diffable, and traceable.
- **Support-Free FDM Rules:** Default to 45° bottom bed chamfers (anti-elephant's foot), <=45° overhang checks, nozzle-multiple wall thicknesses, and separate non-overlapping B-Rep bodies for multi-material/multi-part assemblies.
- **Closed-Loop Calibration:** Feed measured physical print deltas back into the profile table (bridging Project 15 into [[18 - Closed-Loop Tolerance & Design Refinement Assistant]]).

## Local Clone Notes
- Studied remotely for [[15 - Spec-to-CAD Parametric Prototype Agent]] (building from scratch in `/Users/chen/Library/CloudStorage/Dropbox/_gemini/ai_engineering_curriculum/15-spec-to-cad`).
