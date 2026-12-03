# Phase 2: Market Analysis, Engineering Design & Request for Funding Brief (RFB)

**Startup Name:** **Mirasa (میراسا)**  
**Status:** In Progress  
**Instructor:** Prof. Aghil Yousefi-Koma  
**Team Lead / CEO:** Sina Sharifi (`810603264`) | **CTO:** Amirali Navidi (`810603319`)  
**Product Focus:** Smart Tunable Vibration-Damped Boring/Turning Bar (SAVD) with Tungsten Core, Viton/FKM Elastomer Springs, PDMS Viscous Oil, Rear Preload Screw & FFT Sensor Guide  

*(See [`../Mirasa_Guidelines.md`](../Mirasa_Guidelines.md) for the authoritative Phase 2 engineering baseline, team role matrix, and final `Startup_Sharifi_Ph2.rar` packaging specifications.)*

---

## Directory Contents

- **`CAD/`** — Mechanical engineering section drawings for the $80\text{ mm}$ Mirasa SAVD boring bar:
  - `SAVD_Longitudinal_Section.jpg` — Full longitudinal cross-section ($900\text{ mm}$ bar, $640\text{ mm}$ overhang, $\text{M}16 \times 1.5$ preload mechanism, rear flange MEMS sensor)
  - `SAVD_Transverse_Section_AA.jpg` — Transverse Section A-A ($\varnothing 80\text{ mm}$ AISI 4140 housing, $\varnothing 46\text{ mm}$ honed bore, $0.75\text{ mm}$ radial oil gap, $\varnothing 38\text{ mm}$ $\text{W-Ni-Fe}$ core)
- **`Simulations/`** — Python dynamic analysis scripts and generated figures:
  - `path1_frequency_analysis.py` (`path1_frf_comparison.png`, `path1_fft_reduction.png`) — 2-DOF FRF & FFT vibration reduction analysis
  - `path2_time_domain_chatter.py` (`path2_chatter_suppression.png`, `path2_surface_roughness.png`) — RK4 regenerative turning & surface finish simulation
  - `path3_stability_lobes.py` (`path3_stability_lobes.png`, `path3_operator_tuning_curve.png`) — Stability Lobe Diagram (SLD) & operator preload tuning curve
- **`Market_Analysis/`** — Market analysis documents & drafts:
  - `فاز دوم.docx` & `فاز دوم.pdf` — Formal Market Analysis Report (Tahmineh Abouei & Anahita Kakavand)
  - `Drafts/ph2.{md,docx,pdf}` — Detailed competitor benchmark, technical validation plan, and bottom-up TAM/SAM/SOM draft
- **`RFB/`** — Request for Funding Brief:
  - `RFB_SAVD_Phase2_MOCK.docx` — Phase 2 RFB draft document awaiting finalized financial figures
- **`Cost_Research/`** — Comprehensive Iran & US manufacturing, BOM, and development cost research:
  - `Data/` — Verified CSV tables and `engineering_assumptions.json`
  - `Deliverables/` — `Anti_Vibration_Bar_Iran_Cost_Analysis.xlsx`, `Anti_Vibration_Bar_International_Cost_Analysis.xlsx`, `بودجه ساده سه فاز.xlsx`, `فهرست منابع پژوهش.pdf`, and Markdown executive summaries
  - `Research/` — Domain findings and `Research_Log` evidence files
  - `Scripts/` — `build_workbooks.py`, `cost_calculations.py`, `presentation.py`, `validate_workbooks.py`
- **`Startup_Ph2_Guidelines.pdf`** — Official Phase 2 course guidelines

---

## Target Delivery Archive (`Startup_Sharifi_Ph2.rar`)

Per [`../Mirasa_Guidelines.md`](../Mirasa_Guidelines.md), the final submission archive will package:
1. `Market_Analysis/` — Final Market Analysis report (PDF & DOCX) + standardized Team Roles Table
2. `RFB/` — Final RFB (`RFB-SAVD-1405-02`, PDF & DOCX)
3. `Financials/` — Consolidated `Financials.xlsx`
4. `Pitch_Deck/` — Midterm presentation (PPTX & PDF, presenter-labeled slides)
5. `References/` — Updated Phase 1 RFP aligned with Mirasa SAVD, technical papers, supplier quotes & field notes
