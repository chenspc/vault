---
type: ai-hardware-profile
printer: Bambu Lab H2C
tags:
  - ai-engineering
  - 3d-printing
  - bambu-h2c
---
	
# Bambu Lab H2C — Design Constraints & Calibrated Tolerances

Use this note as the single source of truth that your AI CAD agents (and Antigravity `AGENTS.md`) read before generating any geometry or `.3mf` assembly.

## Machine Envelope & Hardware Capabilities
- **Dual-nozzle build volume:** `300 x 320 x 325 mm` (single-nozzle up to `325 x 320 x 320 mm` left / `305 x 320 x 325 mm` right)
- **Vortek Hotend System:** Dual toolhead + up to **6 contactless inductive-heated hotends** (up to **7 materials/colors** per print with near-zero purge waste; expandable with AMS)
- **Supported nozzles:** `0.2 mm`, `0.4 mm`, `0.6 mm`, `0.8 mm` (hardened steel, up to `350 °C`)
- **Thermal envelope:** `120 °C` heatbed, `65 °C` actively heated chamber (supports PLA, PETG, TPU, PVA, BVOH, ABS, ASA, PC, PA, PPA, PPS, and CF/GF composites)
- **Motion accuracy:** `< 50 µm` vision-encoder accuracy
- **Built-in cameras:** 1080p Live View, 1080p Nozzle macro, Toolhead camera (plus BirdsEye camera on Laser Edition)

## Design-for-H2C Rules for AI Agents
1. **Exploit multi-material geometry natively:** Design rigid structural frames (PETG/ASA/PA-CF) with separate, non-overlapping B-rep bodies for soft TPU grips/gaskets or dedicated breakaway/soluble support interfaces (PVA/BVOH/PLA-on-PETG).
2. **Use nozzle-multiple wall thicknesses:** For a `0.4 mm` nozzle, default thin walls to multiples of `0.42–0.45 mm` (e.g., `1.68 mm` or `2.52 mm`) to avoid gap-fill artifacts.
3. **Export ISO STEP or multi-body 3MF:** Preserve exact curved geometry and per-body extruder assignments for Bambu Studio instead of single-blob STLs.
4. **Enforce printability limits:** Flag overhangs steeper than `45°` unless a dedicated support-interface body is assigned, and chamfer bottom edges (`0.4–0.8 mm`) to prevent elephant's foot.

## Calibrated Fit & Tolerance Table (Update After Test Coupons)
| Material | Press Fit (mm) | Snug / Sliding Fit (mm) | Loose Clearance (mm) | Heat-Set Insert Oversize (mm) | Shrinkage Note |
|---|---|---|---|---|---|
| PLA | `0.10` | `0.20` | `0.35` | `+0.00` | Baseline |
| PETG | `0.15` | `0.25` | `0.40` | `+0.05` | Watch stringing on fine threads |
| ABS / ASA (65°C chamber) | `0.15` | `0.25` | `0.40` | `+0.05` | Measure XY shrinkage (~0.3–0.5%) |
| PA-CF / PPA-CF | `0.15` | `0.25` | `0.40` | `+0.05` | Dry filament thoroughly; 0.6 mm nozzle recommended |
| TPU 95A | `-0.10` | `0.15` | `0.30` | N/A | Pair with rigid shell via mechanical interlocks |
