# Phase 2: Engineering Models, Cost Research, Simulations & Technical Assumptions

**Startup Name:** **Mirasa (میراسا)**  
**Instructor:** Prof. Aghil Yousefi-Koma  
**Team Lead / CEO:** Sina Sharifi (`810603264`) | **CTO:** Amirali Navidi (`810603319`)  
**Frozen Baseline:** **Dimension Set B (`960 mm` Baseline)** — `D = 80 mm`, `L_total = 960 mm`, `Overhang = 640 mm (L/D = 8)`, `Shank = 320 mm (4D)`, internal bore `Ø48 × 190 mm` (`16 mm` wall), `W-Ni-Fe` core `Ø40 × 132 mm` (`m_d = 2.986 kg` at `18.0 g/cm³`), `121.35 mL` `10,000 cSt` PDMS, and `0.75 mm` radial gap via stepped bore / centering sleeve (`MECH-008`).

*(Authoritative deliverables are stored in [`Deliverables/`](Deliverables/) and locally packaged as `../Deliverables_RAR/Startup_Sharifi_Ph2.rar` [gitignored per [`../DIRECTORY_PROTOCOL.md`](../DIRECTORY_PROTOCOL.md)]. Course guidelines are stored in [`../00_Guidelines & References/`](../00_Guidelines%20%26%20References/). Cost/import reconciliation and open technical/commercial status are documented in [`../STARTUP_STATUS_AND_ROADMAP_REPORT.md`](../STARTUP_STATUS_AND_ROADMAP_REPORT.md), [`../CHECKLIST_MIRASA_FIX_AND_COMPLETION.md`](../CHECKLIST_MIRASA_FIX_AND_COMPLETION.md), and [`Cost_Research/README.md`](Cost_Research/README.md).)*

---

## Directory Contents

- **`Deliverables/`** — Authoritative submission-ready Phase 2 deliverables:
  - `Market_Analysis/` (`Market_Analysis_Mirasa_Ph2.{docx,pdf,md}`)
  - `RFB/` (`RFB-Mirasa-1405-09.{tex,pdf,md}` — canonical LaTeX-built Mirasa RFB; previous `RFB-SAVD-1405-02.{docx,pdf,md}` preserved alongside)
  - `Financials/` (`Financials.xlsx` + `Financials.md` — 8 live-formula sheets incl. `Y1_Monthly_CashFlow`)
  - `Pitch_Deck/` (`Pitch_Deck_Mirasa_Ph2.pdf` legacy snapshot; `.pptx` removed per user request — active deck lives in `Pitch_Deck_HTML/`)
- **`Pitch_Deck_HTML/`** — Canonical **13-slide** interactive white-mode HTML pitch deck (`presentation/index.html`, `css/`, `js/`, `assets/images/` incl. AI industrial concept renders), presentation framework & timeline (`01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md`), design system (`02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md`), build checklist (`SLIDE_BUILD_CHECKLIST.md`), jury Q&A cheatsheet (`JURY_QA_CHEATSHEET.md`), industrial media prompts guide (`MEDIA_AND_PROMPTS_GUIDE.md`), and PDF preview (`Mirasa_Pitch_Deck_Ph2_Updated.pdf` / `Mirasa_Pitch_Deck_Ph2.pdf`).
- **`References/`** — Updated Ph1 RFP (`Startup_Sharifi_Ph1_RFP_Mirasa_SAVD.{docx,pdf,md}`), `Technical_Comparison/Ph2_TechnicalComparison-Assumptions.{md,docx,pdf}` (CPO benchmark & assumptions), `Engineering_Validation_Status.md`, `REFERENCES_INVENTORY_AND_ACCESS_STATUS.md`, `Supplier_RFQ_Requests.md`, `فهرست منابع پژوهش.{pdf,md}`, plus structured `Customer_Interviews/` (`0/50`), `Written_Supplier_Quotes/`, and `Lab_Test_Logs/` (`TEST-001..012`).
- **`CAD/`** — Canonical **Set B (`960.0 mm`)** section drawings (`SAVD_Longitudinal_Section.jpg`, `SAVD_Transverse_Section_AA.jpg`), Set B engineering notes (`README.md`, `README_CAD_SET_B.md`), and `SOLIDWORKS_FEA_BUILD_SPEC.md`.
- **`Simulations/`** — Canonical rebuilt Set B Python dynamic simulations (`savd_model.py`, `path1_frequency_analysis.py`, `path2_time_domain_chatter.py`, `path3_stability_lobes.py`) and generated 300-DPI figures (`path1..3_*.png`) accounting for turret compliance, `zeta1`, Viton hysteresis, thermal PDMS damping, chip noise, `SF >= 1.5`, `N_lobes = 80`, true harmonic-filtered FFT, and physical `CNMG120408` feed-mark `Ra`.
- **`Cost_Research/`** — Authoritative Iran & US BOM, manufacturing, and 3-phase financial research (Mohammad Besharat): CSV tables, `engineering_assumptions.json`, research sources (`Complete_Research_Sources.md`, `فهرست منابع پژوهش.{tex,pdf}`), and build/validation scripts *(legacy workbooks superseded by `Deliverables/Financials/Financials.xlsx`)*.
- **`Pitch_Deck_Prep/`** — Comprehensive slide-by-slide specification (`PITCH_DECK_SLIDE_BY_SLIDE_SPEC.md`), `>= 20 pt` 2-variable chart datasets & scripts (`CHART_DATASETS_AND_SPECS.md`, `charts/*.png`), and `MEDIA_CLEANUP_MANIFEST.md` (flagging `image3.crdownload`) prepared for a dedicated `.pptx` slide-design chat without altering `Deliverables/Pitch_Deck/`.
- **`Archive/`** — Historical Phase 2 working drafts preserved intact (`Market_Analysis_Drafts/فاز دوم.*`, `ph2.*`, `RFB_Drafts/RFB_SAVD_Phase2_MOCK.docx`, and `Legacy_CAD_SetA/`).


---

## Cross-Phase Synchronization & Locked Decisions (`۱۴۰۵/۰۹/۱۲` Baseline | `۱۴۰۵/۰۹/۱۷` OpEx Review | `۱۴۰۵/۰۹/۱۹` Ph2 Deadline)

* **Locked Team Decisions (`R1`):**
  - **Contingency:** **`20% COO` = `4,210.99 MT`** (`909.59 MT` Ph1 + `3,301.41 MT` Ph2; `4,328.27 MT` Economic NRE; `11,438.28 MT` Ph3 Pilot-10; superseded `5%` benchmark `3,684.83 MT` retained as footnote only).
  - **Row 6 Marketing & `FKM` Mold Tooling:** Row 6 = **`0.00 MT`** cash in 9-month development budget (`41.63 MT` `OHD-010` allocated in Phase 3); custom `FKM` mold tooling (`MECH-006/007`) **explicitly excluded (`0.00 MT`)** from base Ph1+2 budget pending pre-Phase-3 written quote.
  - **Standardized Dates (`YYYY/MM/DD`):** Pricing/FX baseline `۱۴۰۵/۰۹/۱۲` (`299,700 Toman/USD`), COO OpEx review `۱۴۰۵/۰۹/۱۷`, Phase 1 deadline `۱۴۰۵/۰۸/۰۱`, Phase 2 deadline `۱۴۰۵/۰۹/۱۹`.
* **Consolidated Phase 2 Submission Package:** The synchronized, submission-ready Phase 2 business, market, financial, and reference deliverables live inside [`Deliverables/`](Deliverables/) and [`References/`](References/), packaged locally as `../Deliverables_RAR/Startup_Sharifi_Ph2.rar` (gitignored; strictly excluding root governance files `DIRECTORY_PROTOCOL.md`, `AGENTS.md`, `STARTUP_STATUS_AND_ROADMAP_REPORT.md`, and `CHECKLIST_MIRASA_FIX_AND_COMPLETION.md`).
* **Phase 3 Presentation Integration:** Following the COO's final presentation plans in [`../Phase 3/Presentation_Plan/README.md`](../Phase%203/Presentation_Plan/README.md), `Deliverables/Financials/Financials.xlsx`, the RFB, Market Analysis, Pitch Deck prep specs, and [`References/Engineering_Validation_Status.md`](References/Engineering_Validation_Status.md) reflect Y1/Y2 fixed OpEx (`1,260.00 / 1,638.00 MT`), 12-month Year-1 cash flow (`Y1_Monthly_CashFlow`), and 3-level Break-Even metrics.
* **Official Phase 2 Guideline Compliance Summary ([`Startup_Ph2_Guidelines.pdf`](../00_Guidelines%20%26%20References/Startup_Ph2_Guidelines.pdf), [`Mirasa_Guidelines.md`](../Mirasa_Guidelines.md) & [`UT_ENGINEERING_PAMPHLET_GUIDELINES.md`](../00_Guidelines%20%26%20References/UT_ENGINEERING_PAMPHLET_GUIDELINES.md)):**
  - `Deliverables/Market_Analysis/` (`PDF` + `.docx`): Includes all 4 mandatory market pillars (explicit `استفاده‌کننده / خریدار / تصمیم‌گیر خرید` triad, geographic scope, willingness to pay, purchase barriers, 5-criterion competitor table, TAM/SAM/SOM, technology trends, changing customer needs, entry barriers, domain requirements, `۱۴۰۵/۰۹/۱۲` access dates, unbundled IEEE citations `[1]–[26]`, and formal `۴-۳. نتیجه‌گیری و جمع‌بندی بازار`) + UT Pamphlet typography (`B Nazanin`/`Times New Roman` only, pure black text, `بسمه تعالی` after cover, all 6 student IDs on cover, Persian footer numerals `صفحه ۱ از N`, zero `U+066B`/`U+066C`, repeated `(ادامه)` headers).
  - `Deliverables/RFB/` (`PDF` + `.docx`): Single locked request **`4,210.99 MT` (`20% COO`)**, Row 6 `0.00 MT` (`41.63 MT` Ph3), FKM mold exclusion, `1.20 MT` MOQ Buffer, explicit `زمان تقریبی رسیدن به درآمد`, 1 Primary Owner + collaboration scope per row in `جدول ۴-۱`, and UT Pamphlet formatting.
  - `Deliverables/Financials/` (`Financials.xlsx`): Fixed `9Month_Allocation!B28`, locked `20% COO` primary request, uniform workbook formatting across all 8 sheets (`0` formula errors).
  - `Deliverables/Pitch_Deck/` vs. `Pitch_Deck_Prep/`: Existing `Deliverables/Pitch_Deck/Pitch_Deck_Mirasa_Ph2.{pptx,pdf}` is kept untouched in this pass; complete redesign material (`Rule of 6`, `>= 20 pt` charts, `Slide 8` matrix, `8` Backup Slides, `image3.crdownload` cleanup list) is staged in `Pitch_Deck_Prep/` for a new slide-design chat.
  - `References/`: Unified Ph1 RFP + `Technical_Comparison/`, `REFERENCES_INVENTORY_AND_ACCESS_STATUS.md` (zero fabricated copyrighted PDFs), `فهرست منابع پژوهش.pdf`, and transparently labeled templates for `Customer_Interviews/` (`0/50`), `Written_Supplier_Quotes/`, and `Lab_Test_Logs/` (`TEST-001..012`), paired with canonical `CAD/` and `Simulations/`.
