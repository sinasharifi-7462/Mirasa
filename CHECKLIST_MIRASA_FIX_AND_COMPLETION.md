# Mirasa (SAVD) — Persistent Step-by-Step Fix & Completion Checklist

**Document ID:** `CHK-MIRASA-1405-09-12`  
**Project:** Mirasa (`میراسا`) — Smart Tunable Vibration-Damped Boring & Turning Bar (`SAVD`)  
**Frozen Mechanical Baseline:** **Dimension Set B** (`D = 80.0 mm`, `L_total = 960.0 mm`, `Overhang = 640.0 mm` [`L/D = 8`], `Shank = 320.0 mm` [`4D`], `W-Ni-Fe` core `Ø40.0 × 132.0 mm` / `m_d = 2.986 kg`, `121.35 mL` `10,000 cSt` PDMS, `0.75 mm` radial gap, `SF >= 1.5`)  
**Locked Pricing & FX Baseline:** **`۱۴۰۵/۰۹/۱۲`** (`2026-12-03`, Spot FX `299,700 Toman/USD`) | **COO OpEx & Presentation Review:** **`۱۴۰۵/۰۹/۱۷`** (`2026-12-08`, بر پایه نرخ‌های `۱۴۰۵/۰۹/۱۲`)  
**Course Deadlines:** Phase 1 Initial Deadline **`۱۴۰۵/۰۸/۰۱`** *(historical PZT archive `۱۴۰۵/۰۹/۰۲`)* | Phase 2 Submission Deadline **`۱۴۰۵/۰۹/۱۹`**  

> **Status Legend (Zero-Fabrication Integrity):**
> - `[x]` **Completed** — Verified complete inside this workspace.
> - `[~]` **In Progress (Pending Final Verification Gate & Git Sync)** — Assigned to final post-M6 verification (`Gate 1` / `Gate 2`) and `github-sync` push.
> - `[ ]` **Transparently Pending (External / Field / Hardware / Future Chat)** — Requires real-world customer interviews, written vendor quotes, lab/workshop testing, native 3D CAD/FEA, official phone/referee confirmation, UT database journal PDFs, or `.pptx` slide design in a dedicated new chat.

---

## Locked Autonomous Team Decisions (R1)

These four decisions are **LOCKED** across every spreadsheet, Word report, LaTeX source, markdown file, and Pitch Deck preparation spec:

1. **Contingency Budget (`20% COO` = `4,210.99 MT`):**
   - **9-Month Cash Funding Request:** **`4,210.99 MT`** (`$14,050.69` @ `299,700 Toman/USD`) = Direct Cash `3,509.36 MT` (`83.3%`) + `20%` Engineering & Import Risk Reserve `701.63 MT` (`16.7%`).
   - **Phase Split:** Phase 1 (`M1–M3`) = **`909.59 MT`** | Phase 2 (`M4–M9`) = **`3,301.41 MT`**.
   - **Economic NRE & Phase 3:** Economic NRE (`+ 98.74 MT` team in-kind + `1.20 MT` MOQ buffer + `20%` on economic base) = **`4,328.27 MT`** | Phase 3 Pilot-10 (`20%` reserve) = **`11,438.28 MT`** | 3-Phase Cash Total = **`15,649.27 MT`** (`15,817.19 MT` economic).
   - *Footnote Policy:* Retain a single brief footnote noting that the `5%` administrative benchmark (`3,684.83 MT`) was evaluated and superseded by the `20%` engineering reserve (`4,210.99 MT`). All primary ask tables and executive summaries state **`4,210.99 MT`**.
2. **Row 6 Marketing (`0.00 MT`) & Custom FKM Mold Tooling (`MECH-006/007`):**
   - **Row 6 (9-Month Marketing & Commercialization):** Locked at **`0.00 MT` cash** in the 9-month (Phase 1+2) development budget. Months 8–9 technical discovery executes via **team in-kind hours (`Row 4`: `98.74 MT`)** and **pilot units in Rows 2 & 5**, while **`41.63 MT` (`$138.89`, `OHD-010`)** commercial marketing/demo rollout is allocated inside **Phase 3 (`9Month_Allocation!G22`)**.
   - **Custom FKM Mold Tooling (`MECH-006/007`):** **Explicitly Excluded from Base Phase 1+2 Budget (`0.00 MT`)**. Phase 1+2 prototypes use machined/workshop `FKM` rings (`$1.48/ring` workshop equivalent); custom series mold tooling (`samentejarat.com`) is documented as an explicit out-of-budget Exclusion & Contingent Pre-Phase-3 Capex item (`[خارج از بودجه پایه فاز ۱+۲ — منوط به اخذ پیش‌فاکتور کتبی ثامن تجارت پیش از تولید سری پایلوت فاز ۳]`).
3. **Standardized Dates (`YYYY/MM/DD` + BIDI Protection):**
   - Pricing & FX Baseline = **`۱۴۰۵/۰۹/۱۲`** (`2026-12-03`); COO OpEx & Presentation Review = **`بازبینی عملیاتی ۱۴۰۵/۰۹/۱۷`** (`2026-12-08`, بر پایه نرخ‌های `۱۴۰۵/۰۹/۱۲`); Phase 1 Deadline = **`۱۴۰۵/۰۸/۰۱`**; Phase 2 Deadline = **`۱۴۰۵/۰۹/۱۹`**.
   - Strictly `YYYY/MM/DD` everywhere (fix any reversed `DD/MM/YYYY` Jalali dates or garbled Persian month-name dates), wrapped in LTR runs (`<w:rtl w:val="0"/>`) in Word and `\lr{...}` in XeLaTeX.
4. **Verified Contact Phone & §9 Referees (Zero Invention):**
   - **Official Team Phone:** Placeholder **`[شماره تماس رسمی سرگروه: نیازمند درج پیش از ارسال نهایی]`** kept (dummy `0912-000-0000` must never be used).
   - **§9 Referees:** (1) Verified: **جناب آقای دکتر عقیل یوسفی‌کما**; (2) Manufacturing Faculty: **`[نام عضو هیئت علمی ساخت و تولید: نیازمند تأیید و درج پیش از ارسال]`**; (3) Industry Referee: **`مهندس عارف نظری`** `[داور صنعتی مدعو — نام‌برده‌شده در صورتجلسه اول؛ سمت سازمانی، واحد صنعتی و اطلاعات تماس نیازمند تأیید پیش از ارسال]`.

---

## Part A — Technical & Document Execution Checklist (R1–R6)

### R1. Persistent Checklist & Root/README Synchronization (`Milestone M1`)
- [x] Move `Startup_Sharifi_Ph2/STARTUP_STATUS_AND_ROADMAP_REPORT.md` to repo root `STARTUP_STATUS_AND_ROADMAP_REPORT.md` (excluding it from `Startup_Sharifi_Ph2.rar`) and update with locked `20% COO` (`4,210.99 MT`), Row 6 (`0.00 MT` + `41.63 MT` Ph3), FKM mold exclusion, `۱۴۰۵/۰۹/۱۲` baseline + `۱۴۰۵/۰۹/۱۷` OpEx review, and updated Ph1/Ph2 status.
- [x] Create `CHECKLIST_MIRASA_FIX_AND_COMPLETION.md` at repo root covering R1–R6, locked decisions, and transparent pending external/field/slide-design tracking.
- [x] Update `Mirasa_Guidelines.md` with locked `20% COO`, Row 6, FKM mold exclusion, `YYYY/MM/DD` dates (`۱۴۰۵/۰۸/۰۱`, `۱۴۰۵/۰۹/۱۲`, `۱۴۰۵/۰۹/۱۷`, `۱۴۰۵/۰۹/۱۹`), `Phase 2/Pitch_Deck_Prep/`, and root report/checklist links.
- [x] Synchronize `README.md`, `Phase 1/README.md`, `Phase 2/README.md`, `Phase 3/README.md`, and `Phase 3/Presentation_Plan/README.md` with locked R1 decisions, fixed links to `STARTUP_STATUS_AND_ROADMAP_REPORT.md`, and `CHECKLIST_MIRASA_FIX_AND_COMPLETION.md` references.

### R2. Global PDF, Typography & Academic Formatting (`Milestones M2, M3, M4`)
- [x] **Eliminate `U+066B` (Arabic Decimal) & `U+066C` (Arabic Thousands) zero-glyph bugs:** Replace all `U+066B`/`U+066C` characters across `.docx` and `.tex` sources with LTR-run ASCII `.` / `,` (`4,210.99`, `1,700.08`, `1.20 MT`) or clean integer Persian digits.
- [x] **Fix BIDI text flips:** Place Latin equations/units in explicit LTR runs (`<w:rtl w:val="0"/>` / `\lr{...}`): `SF >= 1.5` (not flipped `1.5 = SF`), `20–60 °C` (not `C°۶۰–۲۰`), `N_lobes = 80` (not `(lobes=80_N)`), `Set B (Sims 2007): f1 = 140.0 Hz`.
- [x] **Enforce `B Nazanin` + `Times New Roman` only & pure black `#000000` text:** Strip `Calibri`, `Arial`, `B Titr`, `Sahel`, `Tahoma` from all formal report `.docx`/`.tex`/`.sty` files and remove `#003366` / `#EE0000` / `#2E74B5` text coloring.
- [x] **Standardize covers, `بسمه تعالی`, margins, indents & footers:** All 6 student IDs + UT emblem on covers (no `بسمه تعالی` on cover); centered `بسمه تعالی` on body page 1; `2.50 cm` margins; `1.0–1.27 cm` first-line indent (`indentfirst`); fix hanging bullets (`w:right="720" w:hanging="255"`); Persian footer numerals (`hindi` in Word / `arabic` in XePersian after unnumbered cover).
- [x] **Booktabs tables & split-table `(ادامه)` headers:** Zero vertical borders, `keep_with_next` on captions and header rows, `cantSplit` on rows, repeated header row + `(ادامه)` on every split table (`Market_Analysis` `جدول ۱-۱`, `۳-۱`, `۳-۳`; `RFB` `جدول ۵-۱`; `RFP` `جدول ۱`–`۵` / `۴-۱`).

### R3. Phase 1 Deliverables (`Milestone M2` + `M6` Assembly)
- [x] Update `Phase 1/Deliverables/utacademic.sty` & `utcovers.sty` to pure black `#000000`, `B Nazanin` + `Times New Roman`, `1.0 cm` `parindent` + `indentfirst`.
- [x] Rewrite `Phase 1/Deliverables/Startup_Navidi_Ph1_Report.{tex,docx,pdf,md}` & `Phase 1/Scripts/build_persian_report.py` to **2-page `SAVD Set B (960.0 mm)`** (remove `PZT`, `FPGA`, `Eddy Current`, `[در حال نهایی‌سازی]`, and legacy surname typo -> `تهمینه ابویی`).
- [x] Unify `Phase 1/Deliverables/Startup_Navidi_Ph1_RFP.{tex,pdf,docx,md}`, `Phase 1/Scripts/build_persian_rfp.py`, and `Startup_Sharifi_Ph2/References/Startup_Navidi_Ph1_RFP_Mirasa_SAVD.{docx,pdf}` across all 9 official RFP sections + §10, adding `حوزه پاسخ‌گویی` (`جدول ۱`), Primary Owner + collaboration scope (`جدول ۲` WBS), `Den Hartog` & `Sims (2007)` + `Altintas & Weck (2004)` (§6), `1.20 MT` MOQ (fixing legacy MOQ typo), `L/D >= 6` in `.md`, locked `4,210.99 MT` (`20% COO`), Row 6 (`0.00 MT` + `41.63 MT` Ph3), FKM mold exclusion, `۱۴۰۵/۰۹/۱۲` baseline, and transparent phone/§9 referee placeholders.
- [x] Replace `PZT` catalog in `Phase 1/References/README_References_Catalog.md` with `SAVD` references catalog + `REFERENCES_INVENTORY_AND_ACCESS_STATUS.md` (`M2`), then copy M3 `SAVD` references (`CAD/`, `Simulations/`, `Engineering_Validation_Status.md`, `Supplier_RFQ_Requests.md`, `فهرست منابع پژوهش.pdf`) and pack/verify `Phase 1/Deliverables/Startup_Sharifi_Ph1.rar` (`M6`).

### R4. Phase 2 Reports, Excel & Technical Files (`Milestones M3 & M4`)
- [x] **`Startup_Sharifi_Ph2/Financials/Financials.xlsx` (`M3`):** Fix `9Month_Allocation!B28` (`$52,776.74` 3-phase USD moved out of Phase 1 column to dedicated summary row), lock `20% COO` (`4,210.99 MT`) as primary request, lock Row 6 (`0.00 MT` in 9-mo; `41.63 MT` in Ph3 `OHD-010`) and FKM mold exclusion, apply consistent `Tahoma` workbook formatting across all 8 sheets (`0` formula errors), and update `Phase 2/Cost_Research/README.md`.
- [x] **`Startup_Sharifi_Ph2/Market_Analysis/Market_Analysis_Mirasa_Ph2.{docx,pdf}` (`M4`):** Delete duplicate `جدول ۱-۱` intro (`P038`), fix `جدول ۱-۳` orphan, separate `استفاده‌کننده / خریدار / تصمیم‌گیر خرید`, add willingness to pay, purchase barriers, changing customer needs, entry barriers, domain requirements, and formal `۴-۳. نتیجه‌گیری و جمع‌بندی بازار`, fix `[1]–[2]` guillemets, add `۱۴۰۵/۰۹/۱۲` access dates to `[14]–[22]`, unbundle `[16]`, `[18]`, `[19]`, `[21]` into `[16]..[26]`, apply R2 formatting + Next-Page Section Break after cover (`صفحه ۱ از N`), and export PDF via Word COM.
- [x] **`Startup_Sharifi_Ph2/RFB/RFB-SAVD-1405-02.{docx,pdf}` (`M4`):** Lock `4,210.99 MT` (`20% COO`), settle Row 6 & FKM mold exclusion, fix zero-glyph MOQ (`1020` -> `1.20 MT`), assign 1 Primary Owner + collaboration scope per row in `جدول ۴-۱`, state explicit `زمان تقریبی رسیدن به درآمد` in §1 and §4, apply R2 formatting + Next-Page Section Break after cover (`صفحه ۱ از N`), and export PDF via Word COM.
- [x] **`Phase 2/Ph2_TechnicalComparison-Assumptions.{md,docx,pdf}` & `Phase 2/CAD/*.jpg` (`M3`):** Update pre-Set-B numbers (`900 mm`, `2.5 kg`, `110 MT`, `150–200 MT`) to Set B (`960.0 mm`, `2.986 kg`, `924.84 MT` COGS, `1,700.08 MT` / `1,380.36 MT`) with UT Pamphlet formatting + Word COM PDF export; archive legacy CAD renders to `Phase 2/Archive/Legacy_CAD_SetA/`, place Set B renders in `Phase 2/CAD/`, update `Phase 2/CAD/README.md`, and add `SOLIDWORKS_FEA_BUILD_SPEC.md`.

### R5. Pitch Deck Material Preparation Only (`Milestone M5`)
*(Hard Boundary: `Startup_Sharifi_Ph2/Pitch_Deck/Pitch_Deck_Mirasa_Ph2.{pptx,pdf}` is NOT modified; `.pptx` slide design is deferred to a new chat.)*
- [x] Create `Phase 2/Pitch_Deck_Prep/PITCH_DECK_SLIDE_BY_SLIDE_SPEC.md` (Cover with 6 student IDs, Agenda `فهرست`, 9 Phase 2 sections incl. Slide 8 `قیمت / کارایی / خدمات / محدودیت‌ها`, `تشکر و قدردانی`, 8 Backup Slides, presenter names, Rule of 6, `>= 20 pt` typography specs, locked `4,210.99 MT`).
- [x] Create `Phase 2/Pitch_Deck_Prep/CHART_DATASETS_AND_SPECS.md`, `generate_pitch_charts.py`, `datasets/*.csv`, and 6 `charts/*.png` (`<= 2` curves/variables, solid vs. dashed colorblind-safe, `>= 20 pt` labels).
- [x] Create `Phase 2/Pitch_Deck_Prep/MEDIA_CLEANUP_MANIFEST.md` auditing all 22 `ppt/media/` items (flagging `ppt/media/image3.crdownload` and unused legacy images for removal in the next slide-design chat).

### R6. Evidence Templates, Simulations, References, Packaging & Git Sync (`Milestones M3 & M6`)
- [x] Expand `Startup_Sharifi_Ph2/References/Customer_Interviews/` (`PLACEHOLDER_INTERVIEW_LOG.md` with `INT-001..050` + `INTERVIEW_PROTOCOL_AND_QUESTIONNAIRE.md`), `Written_Supplier_Quotes/` (`PLACEHOLDER_PENDING_QUOTES.md` + `UT_LAB_VALUATION_AND_TARIFF_TEMPLATE.md` + `OPEX_CONTRACT_VERIFICATION_LOG.md`), and `Lab_Test_Logs/TEST_001_to_012_PROTOCOLS_AND_LOGS.md` — all uncollected entries transparently labeled (`M3`).
- [x] Re-run `Phase 2/Simulations/path1..3.py` and verify output parity with `Startup_Sharifi_Ph2/References/Simulations/` (`M3`).
- [x] Create `REFERENCES_INVENTORY_AND_ACCESS_STATUS.md` in `Startup_Sharifi_Ph2/References/` and `Phase 1/References/` documenting exact DOIs/URLs without fabricating copyrighted PDFs (`M2`/`M3`).
- [x] Reformat `فهرست منابع پژوهش.tex` -> `.pdf` via `xelatex` (fixing reversed date and garbled BIDI numerals) in `Phase 2/Cost_Research/Deliverables/` and `Startup_Sharifi_Ph2/References/` (`M3`).
- [x] Populate `Phase 1/References/` with `SAVD` CAD/Simulations/`Engineering_Validation_Status.md`/`Supplier_RFQ_Requests.md`/`فهرست منابع پژوهش.pdf`, assemble clean `Phase 1/Deliverables/Startup_Sharifi_Ph1/` (`01_گزارش_موضوع_Report`, `02_درخواست_پروپوزال_RFP`, `03_مستندات_پشتیبان_References`), and pack + verify `Phase 1/Deliverables/Startup_Sharifi_Ph1.rar` (`44` entries, `11,668,736` bytes) and root `Startup_Sharifi_Ph2.rar` (`44` entries, `18,375,049` bytes) (`UnRAR.exe t` & `l` with `0` errors, strictly excluding `STARTUP_STATUS_AND_ROADMAP_REPORT.md` and `CHECKLIST_MIRASA_FIX_AND_COMPLETION.md`) (`M6`, re-synced post-M2/M3/M4 repairs).
- [x] Run final Gate 1 & Gate 2 automated PDF (`fitz`), Excel (`openpyxl`), simulation, and visual PNG checks (`PASS=219, FAIL=0`; `Reviewer Shard 1`, `Reviewer Shard 2`, and `Empirical Challenger` all passed), then synchronize repository via `.agents/skills/github-sync/SKILL.md`.

---

## Part B — Transparently Pending External, Field, Hardware & Slide-Design Items

These items **cannot** be fabricated or simulated as completed inside this repository pass and remain explicitly `[ ]` open pending real-world action or a dedicated next chat:

1. **Customer Discovery Field Interviews (`0 / 50` Completed):**
   - [ ] Conduct and log `INT-001..050` structured CNC shop interviews (`Rentech` targets, MAPNA TUGA, SADRA, Arak, agile CNC shops) in `Startup_Sharifi_Ph2/References/Customer_Interviews/PLACEHOLDER_INTERVIEW_LOG.md` to validate WTP (`1,380–1,700 MT`), conversion (`8–30` 3-yr SOM), and direct-B2B vs. distributor channel friction.
2. **Written Supplier Proforma Invoices, Customs HS/OFAC & OpEx Contracts:**
   - [ ] Obtain stamped/written vendor quotes in `Written_Supplier_Quotes/` for `W-Ni-Fe` (`MAT-002`, non-US near-net sintering), deep honing (`MFG-003..012`), `PDMS 10,000 cSt` (`MAT-003`), pre-Phase-3 custom `FKM` mold tooling (`MECH-006/007` via `samentejarat.com`), and sensors (`ELEC-005/006`), plus 1 brand-new `Ø80 mm` competitor importer quote.
   - [ ] Obtain licensed customs broker statutory `HS`-code tariff + `OFAC` dual-use (`>90% W`) clearance confirmation (`LOG-001`).
   - [ ] Attach signed workshop lease & payroll contracts backing `1,260.00 MT` Y1 / `1,638.00 MT` Y2 OpEx and UT `CAST` lab tariff sign-off (`5,676.32 MT` in-kind valuation).
3. **Physical Hardware Prototyping & Lab/Workshop Tests (`TEST-001..012`):**
   - [ ] Build native parametric `SolidWorks` (`.SLDPRT`/`.SLDASM`) Set B assembly + run 3D FEA (modal, cavity stiffness `< 5%` drop, pushrod `MECH-014` buckling) and `MSC ADAMS` transient cutting shock.
   - [ ] Execute physical lab/workshop tests `TEST-001..012` (`Impact Hammer FRF`, `FKM` compression/hysteresis, `PDMS` thermal sweep `20–60 °C`, 8-hr shaker/seal endurance, rear-flange vs. tip `SNR` `TEST-009`, and matched A/B CNC lathe cutting `TEST-008`) and record measured `Ra` & `b_lim` in `Lab_Test_Logs/`.
4. **Pending Identity/Administrative Confirmations & Copyrighted PDFs:**
   - [ ] Insert Sina Sharifi's verified official phone number in `Startup_Navidi_Ph1_RFP.*` (replacing `[شماره تماس رسمی سرگروه: نیازمند درج پیش از ارسال نهایی]`).
   - [ ] Confirm §9 manufacturing faculty referee name and `مهندس عارف نظری`'s official organization/title/contact info in `Startup_Navidi_Ph1_RFP.*`.
   - [ ] Download copyrighted full-text journal PDFs (`Den Hartog 1956`, `Sims 2007`, `Altintas & Weck 2004`) via University of Tehran library access into `References/`.
5. **Pitch Deck `.pptx` Slide Design (New Chat) & Phase 3 Deliverables:**
   - [ ] Design/rebuild `Startup_Sharifi_Ph2/Pitch_Deck/Pitch_Deck_Mirasa_Ph2.{pptx,pdf}` in a **dedicated new slide-design chat** using `Phase 2/Pitch_Deck_Prep/` (`PITCH_DECK_SLIDE_BY_SLIDE_SPEC.md`, `charts/*.png`, `MEDIA_CLEANUP_MANIFEST.md` to purge `image3.crdownload`).
   - [ ] Confirm Phase 3 defense language/duration (`18 / 36 min` Persian vs. `15 min` English) with Prof. Yousefi-Koma, complete patent FTO brief (`US3447402A` / `KM4X63`), author full Phase 3 Business Plan (`BP`), and assemble `Startup_Sharifi_Ph3.rar`.
