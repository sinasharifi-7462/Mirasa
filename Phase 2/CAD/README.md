# Phase 2 CAD Working Folder — Frozen Dimension Set B (`960 mm` Baseline)

The legacy conceptual renders `SAVD_Longitudinal_Section.jpg` and `SAVD_Transverse_Section_AA.jpg` pre-date the **Dimension Set B (`960 mm` Baseline)** freeze and retain legacy Set A labels (`900 mm / 260 mm / Ø46 / 17 mm wall / Ø38×122 mm / 2.5 kg`).

All native SolidWorks modeling (`.SLDPRT` / `.SLDASM`), GD&T tolerances, and 3D `FEA` stress/modal checks must strictly enforce **Set B**:
- `D = 80 mm`, `L_total = 960 mm`, `Overhang = 640 mm (L/D = 8)`, `Shank = 320 mm (4D)`
- Honed cavity `Ø48 × 190 mm` (`16 mm` wall, `Ra <= 0.8 µm`) + `Ø12 mm` rear passage (`MECH-014` pushrod)
- `W-Ni-Fe` core `Ø40 × 132 mm` (`m_d = 2.986 kg` at `18.0 g/cm³`), `121.35 mL` `10,000 cSt` PDMS oil
- `0.75 mm` radial clearance gap established via stepped bore / PTFE centering sleeve (`MECH-008`)
- `CNMG120408` insert pocket (`MECH-001`) and `M16×1.5` preload + `51102` thrust bearing

See [`../../Startup_Sharifi_Ph2/References/CAD/README_CAD_SET_B.md`](../../Startup_Sharifi_Ph2/References/CAD/README_CAD_SET_B.md) and [`../../Startup_Sharifi_Ph2/References/Engineering_Validation_Status.md`](../../Startup_Sharifi_Ph2/References/Engineering_Validation_Status.md) for full Purchase Gate requirements.
