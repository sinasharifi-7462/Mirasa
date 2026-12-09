# Phase 2: Engineering Models, Cost Research, Simulations & Technical Assumptions

**Startup Name:** **Mirasa (میراسا)**  
**Instructor:** Prof. Aghil Yousefi-Koma  
**Team Lead / CEO:** Sina Sharifi (`810603264`) | **CTO:** Amirali Navidi (`810603319`)  
**Frozen Baseline:** **Dimension Set B (`960 mm` Baseline)** — `D = 80 mm`, `L_total = 960 mm`, `Overhang = 640 mm (L/D = 8)`, `Shank = 320 mm (4D)`, internal bore `Ø48 × 190 mm` (`16 mm` wall), `W-Ni-Fe` core `Ø40 × 132 mm` (`m_d = 2.986 kg` at `18.0 g/cm³`), `121.35 mL` `10,000 cSt` PDMS, and `0.75 mm` radial gap via stepped bore / centering sleeve (`MECH-008`).

*(Authoritative deliverables are packaged in [`../Startup_Sharifi_Ph2/`](../Startup_Sharifi_Ph2/). Course guidelines are stored in [`../00_Guidelines & References/`](../00_Guidelines%20%26%20References/). Cost/import reconciliation and open technical/commercial status are documented in [`../Startup_Sharifi_Ph2/STARTUP_STATUS_AND_ROADMAP_REPORT.md`](../Startup_Sharifi_Ph2/STARTUP_STATUS_AND_ROADMAP_REPORT.md) and [`Cost_Research/README.md`](Cost_Research/README.md).)*

---

## Directory Contents

- **`CAD/`** — Conceptual section drawings (`SAVD_Longitudinal_Section.jpg`, `SAVD_Transverse_Section_AA.jpg`) and Set B CAD freeze instructions (`README.md`).
- **`Simulations/`** — Rebuilt Set B Python dynamic simulations (`savd_model.py`, `path1_frequency_analysis.py`, `path2_time_domain_chatter.py`, `path3_stability_lobes.py`) and generated 300-DPI figures (`path1..3_*.png`) accounting for turret compliance, `zeta1`, Viton hysteresis, thermal PDMS damping, chip noise, `SF >= 1.5`, `N_lobes = 80`, true harmonic-filtered FFT, and physical `CNMG120408` feed-mark `Ra`.
- **`Ph2_TechnicalComparison-Assumptions.{md,docx,pdf}`** — CPO technical benchmark and engineering assumption/validation analysis (Saghi Asadi). *(Note: contains pre-Set-B legacy figures [`900 mm`, `2.5 kg` core, `110 MT` Mirasa / `150–200 MT` Sandvik prices] and still needs updating to `Set B 960 mm` & the `100%` import model; the synchronized benchmark lives in `Startup_Sharifi_Ph2/Market_Analysis/`.)*
- **`Cost_Research/`** — Authoritative Iran & US BOM, manufacturing, and 3-phase financial research (Mohammad Besharat): CSV tables, `engineering_assumptions.json`, Excel workbooks, research logs, and build/validation scripts.
- **`Archive/`** — Historical Phase 2 working drafts preserved intact (`Market_Analysis_Drafts/فاز دوم.*`, `ph2.*`, and `RFB_Drafts/RFB_SAVD_Phase2_MOCK.docx`).


---

## Cross-Phase Synchronization Note (1405/09/17 / 2026-12-08)

* **Consolidated Phase 2 Submission Package:** Early engineering tradeoffs, CAD explorations, simulations, and baseline cost research live here in `Phase 2/`. The synchronized, submission-ready Phase 2 business, market, financial, and pitch deliverables are maintained in [`../Startup_Sharifi_Ph2/`](../Startup_Sharifi_Ph2/) (`RFB-SAVD-1405-02`, `Market_Analysis_Mirasa_Ph2`, `Financials.xlsx`, `Pitch_Deck_Mirasa_Ph2`, and `References/`).
* **Phase 3 Presentation Integration:** Following the COO's final presentation plans in [`../Phase 3/Presentation_Plan/README.md`](../Phase%203/Presentation_Plan/README.md), `Startup_Sharifi_Ph2/Financials/Financials.xlsx`, the RFB, Market Analysis, Midterm Pitch Deck, and [`../Startup_Sharifi_Ph2/References/Engineering_Validation_Status.md`](../Startup_Sharifi_Ph2/References/Engineering_Validation_Status.md) have been updated with Y1/Y2 fixed OpEx (`1,260 / 1,638 MT`), 12-month Year-1 cash flow (`Y1_Monthly_CashFlow`), 3-level Break-Even metrics, and CPO/CTO slide traceability.
* **Official Phase 2 Guideline Compliance Checklist ([`Startup_Ph2_Guidelines.pdf`](../00_Guidelines%20%26%20References/Startup_Ph2_Guidelines.pdf), [`Mirasa_Guidelines.md`](../Mirasa_Guidelines.md) & [`UT_ENGINEERING_PAMPHLET_GUIDELINES.md`](../00_Guidelines%20%26%20References/UT_ENGINEERING_PAMPHLET_GUIDELINES.md)):**
  - `Market_Analysis/` (`PDF` + `.docx`): Must include all 4 mandatory market pillars (explicit End User / Buyer / Decision-Maker distinction, geographic scope, ability & willingness to pay, purchase barriers, 5-criterion competitor table, TAM/SAM/SOM with unit/year/geography/method, technology trends, changing customer needs, entry barriers, domain requirements, access dates on all sources, collected data/estimate/assumption separation, and formal market conclusion) + 6-member roles table + UT Pamphlet formatting (`Booktabs` with zero vertical borders, repeated headers with `(ادامه)` on split tables, `1.0–1.27 cm` first-line indent, `2.5 cm` right margin without hanging bullet overflow, `B Nazanin`/`Times New Roman` only, pure black text, `بسمه تعالی` after cover, no duplicate intro paragraphs, and fixing both `U+066C` [`٬`] and `U+066B` [`٫`] rendering as `۰` in PDF).
  - `RFB/` (`PDF` + `.docx`): Must include real achievements vs. open assumptions, single locked requested capital total matching row sum (resolving Row 6 `0.00` and `5% RFB` vs `20% COO`), fixing the `1.020 MT` vs `1.20 MT` MOQ Buffer typo and `U+066B`/`U+066C` zero-glyph PDF rendering, proposed funding method, approximate time to revenue, team-vs-new capital separation, primary owner + collaboration limits on shared milestones, and 6-member roles table.
  - `Financials/` (`Financials.xlsx`): Editable formulas/assumptions matching `RFB` Table 1 100%, base & conservative scenarios, and Year-1 monthly cash flow (`924` live formulas, `0` errors).
  - `Pitch_Deck/` (`.pptx` + `PDF`): All 9 required sections, presenter name on every slide, team roles summary, readable charts/tables (`Sans-Serif`, `>= 20 pt` body `26–32 pt` / title `36–44 pt` per `Pamphlet.pdf` §12-2, Rule of 6, light/white background, `<= 2` variables/chart, solid/dashed colorblind curves, and removal of corrupt `.crdownload` media).
  - `References/`: Synchronized Ph1 RFP + updated 2-page Ph1 report, full scientific papers (`Den Hartog`, `Sims`, `Altintas`), competitor catalogs (`Sandvik`, `Kennametal`, `MAQ`, etc.), market evidence, written supplier quotes, and customer interview records — all packaged cleanly as `Startup_Sharifi_Ph2.rar` (with root `STARTUP_STATUS_AND_ROADMAP_REPORT.md` excluded or placed inside `References/`).
