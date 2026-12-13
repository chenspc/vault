---
type: ai-repo
url: "https://github.com/Casys-AI/mcp-build123d"
focus: "Parametric Code-CAD MCP server"
status: reviewed
---

# mcp-build123d

- **GitHub:** https://github.com/Casys-AI/mcp-build123d
- **Focus Area:** Parametric Code-CAD MCP server
- **Why Replicate:** Headless Python/OCCT CAD via MCP with exact mass properties, contact facts, and immutable STEP/STL/GLB exports.

## Patterns Worth Borrowing
- **Content-Addressable Artifact Bus (CAS):** Store generated B-Rep / STEP / tessellated artifacts by hash so downstream renderers, verifiers, and slicers reference immutable artifacts cleanly.
- **Exact B-Rep Kernel Queries:** Compute volume, bounding box, center of mass, solid validity, and interference directly from OCCT rather than estimating from triangle meshes.
- **Dual-Format Delivery:** Keep ISO `.step` for engineering/slicing fidelity and tessellated `.stl`/`.glb` strictly for rendering and visual inspection.
- **Architectural Difference in Project 15:** `mcp-build123d` uses a persistent in-memory Python namespace across calls; for [[Stateless MCP Tool Design]], our from-scratch server isolates each `build123d` run in a stateless subprocess backed by content-addressed artifacts.

## Local Clone Notes
- Studied remotely for [[15 - Spec-to-CAD Parametric Prototype Agent]] (building from scratch in `/Users/chen/Library/CloudStorage/Dropbox/_gemini/ai_engineering_curriculum/15-spec-to-cad`).
