# Phase 2: Engineering Models, Cost Research, Simulations & Technical Assumptions

**Startup Name:** **Mirasa (میراسا)**  
**Instructor:** Prof. Aghil Yousefi-Koma  
**Team Lead / CEO:** Sina Sharifi (`810603264`) | **CTO:** Amirali Navidi (`810603319`)  
**Frozen Baseline:** **Dimension Set B (`960 mm` Baseline)** — `D = 80 mm`, `L_total = 960 mm`, `Overhang = 640 mm (L/D = 8)`, `Shank = 320 mm (4D)`, internal bore `Ø48 × 190 mm` (`16 mm` wall), `W-Ni-Fe` core `Ø40 × 132 mm` (`m_d = 2.986 kg` at `18.0 g/cm³`), `121.35 mL` `10,000 cSt` PDMS, and `0.75 mm` radial gap via stepped bore / centering sleeve (`MECH-008`).

*(Authoritative deliverables are packaged in [`../Startup_Sharifi_Ph2/`](../Startup_Sharifi_Ph2/). Course guidelines are stored in [`../00_Guidelines & References/`](../00_Guidelines%20%26%20References/). Cost & pricing reconciliation is documented in [`../COST_CONFLICT_REPORT.md`](../COST_CONFLICT_REPORT.md).)*

---

## Directory Contents

- **`CAD/`** — Conceptual section drawings (`SAVD_Longitudinal_Section.jpg`, `SAVD_Transverse_Section_AA.jpg`) and Set B CAD freeze instructions (`README.md`).
- **`Simulations/`** — Rebuilt Set B Python dynamic simulations (`savd_model.py`, `path1_frequency_analysis.py`, `path2_time_domain_chatter.py`, `path3_stability_lobes.py`) and generated 300-DPI figures (`path1..3_*.png`) accounting for turret compliance, `zeta1`, Viton hysteresis, thermal PDMS damping, chip noise, `SF >= 1.5`, `N_lobes = 80`, true harmonic-filtered FFT, and physical `CNMG120408` feed-mark `Ra`.
- **`Ph2_TechnicalComparison-Assumptions.{md,docx,pdf}`** — CPO technical benchmark and engineering assumption/validation analysis (Saghi Asadi).
- **`Cost_Research/`** — Authoritative Iran & US BOM, manufacturing, and 3-phase financial research (Mohammad Besharat): CSV tables, `engineering_assumptions.json`, Excel workbooks, research logs, and build/validation scripts.
- **`Archive/`** — Historical Phase 2 working drafts preserved intact (`Market_Analysis_Drafts/فاز دوم.*`, `ph2.*`, and `RFB_Drafts/RFB_SAVD_Phase2_MOCK.docx`).
