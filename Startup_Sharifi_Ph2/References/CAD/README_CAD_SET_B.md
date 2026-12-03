# Set B CAD Engineering Notes (`Startup_Sharifi_Ph2/References/CAD/`)

* **Frozen Geometry Baseline:** **Dimension Set B (`960 mm` Baseline)** — effective `۱۴۰۵/۰۹/۱۲`.
* **Canonical Dimensions for Native SolidWorks Build (`.SLDPRT` / `.SLDASM`):**
  * **Body (`AISI 4140 / 1.7225`):** `D = 80 mm`, `L_total = 960 mm`, `Overhang = 640 mm (L/D = 8)`, `Shank = 320 mm (4D)`.
  * **Internal Cavity:** Honed front chamber `Ø48 × 190 mm` (`Ra <= 0.8 µm`, `16 mm` radial wall, `I_hollow / I_solid = 0.8704`), stepped rear axial passage `Ø12 mm` for preload pushrod `MECH-014`.
  * **Tungsten Heavy-Alloy Core (`W-Ni-Fe`, `95W-3.5Ni-1.5Fe`, `ASTM B777`, `18.0 g/cm³`):** Finished cylinder `Ø40 × 132 mm`, net mass `m_d = 2.986 kg` (raw stock `Ø42 × 140 mm = 3.491 kg`).
  * **Radial Gap & Centering (`0.75 mm`):** Although `(Ø48 - Ø40)/2 = 4.0 mm` nominal diameter difference, the **`0.75 mm` active radial squeeze-film clearance** must be explicitly modeled via a **stepped bore collar and PTFE centering sleeve (`MECH-008`)** flanking the front/rear Viton/FKM elastomer spring rings (`OD 47 / ID 13 / t = 10 mm`).
  * **Viscoelastic Fluid & Preload:** `121.35 mL` of `10,000 cSt` PDMS silicone oil (`88%` fill of `137.90 mL` net chamber void), compressed via `M16×1.5` rear preload screw (`0–6 mm` / `4 turns`), `51102` thrust bearing, and `Ø12 mm` pushrod (`MECH-014`), plus `CNMG120408` detachable insert head (`MECH-001`).

> **Legacy Visual Notice:** `SAVD_Longitudinal_Section.jpg` and `SAVD_Transverse_Section_AA.jpg` in this folder are early conceptual schematics generated prior to the Set B freeze (displaying legacy Set A labels `900 mm / 260 mm / Ø46 / Ø38 / 2.5 kg` and omitting the `Ø12 mm` pushrod `MECH-014`, stepped centering sleeve, and `CNMG120408` insert pocket). Native SolidWorks drawings and 3D `FEA` must be redrawn strictly to frozen **Set B** before the Month 2 steel/WHA purchase gate.
