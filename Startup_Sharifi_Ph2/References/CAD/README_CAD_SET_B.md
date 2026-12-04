# Set B CAD Engineering Notes (`Startup_Sharifi_Ph2/References/CAD/`)

* **Frozen Geometry Baseline:** **Dimension Set B (`960.0 mm` Baseline)** — effective `۱۴۰۵/۰۹/۱۲`.
* **Canonical Dimensions for Native SolidWorks Build (`.SLDPRT` / `.SLDASM`):**
  * **Body (`AISI 4140 / 1.7225`):** `D = 80.0 mm`, `L_total = 960.0 mm`, `Overhang = 640.0 mm (L/D = 8)`, `Shank = 320.0 mm (4D)`.
  * **Internal Cavity:** Honed front chamber `Ø48.0 × 190.0 mm` (`Ra <= 0.8 µm`, `16.0 mm` radial wall, `I_hollow / I_solid = 0.8704`), stepped rear axial passage `Ø12.0 mm` for preload pushrod `MECH-014`.
  * **Tungsten Heavy-Alloy Core (`W-Ni-Fe`, `95W-3.5Ni-1.5Fe`, `ASTM B777`, `18.0 g/cm³`):** Finished cylinder `Ø40.0 × 132.0 mm`, net mass `m_d = 2.986 kg` (raw stock `Ø42.0 × 140.0 mm = 3.491 kg`).
  * **Radial Squeeze-Film Gap & Centering (`0.75 mm`):** Established explicitly via a **stepped bore collar and PTFE centering sleeve (`Ø41.5 mm` ID, `MECH-008`)** flanking the front/rear Viton/FKM elastomer spring rings (`OD 47 / ID 13 / t = 10 mm`).
  * **Viscoelastic Fluid & Preload:** `121.35 mL` of `10,000 cSt` PDMS silicone oil (`88%` fill of `137.90 mL` net chamber void), compressed via `M16×1.5` rear preload screw (`0–6.0 mm` / `4` turns), `51102` thrust bearing, and `Ø12.0 mm` pushrod (`MECH-014`), plus `CNMG120408` detachable insert head (`MECH-001`).

> **Engineering Validation Status:** `SAVD_Longitudinal_Section.jpg` and `SAVD_Transverse_Section_AA.jpg` in this directory are updated conceptual 2D blueprints aligned 100% to frozen **Dimension Set B (`960.0 mm` baseline)**, including the `Ø12.0 mm` pushrod (`MECH-014`), `PTFE` centering sleeve (`0.75 mm` gap), and `CNMG120408` insert head. Native parametric SolidWorks `.SLDPRT/.SLDASM` drawings with `GD&T` tolerances and 3D `FEA` stress/modal checks remain open and must be completed before the Month 2 steel/WHA purchase gate.
