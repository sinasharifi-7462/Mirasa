# Mirasa — Mentor Feedback & 13-Slide Implementation Checklist

**Updated:** `2026-12-19` | **Target:** `Phase 2/Pitch_Deck_HTML/` (branch `main`) | **PDF Preview:** `Mirasa_Pitch_Deck_Ph2.pdf` (`13` pages, `960×540 pts`)

---

## 1. Traceability: All 19 Mentor Comments & User Answers

| # | Mentor Comment / User Instruction | Status | Where Implemented |
| :---: | :--- | :---: | :--- |
| 1 | حذف اسامی از ارائه و گوینده هر بخش؛ آخر ارائه نفر بعدی را نام ببرد | `[x]` | Removed `#speaker-badge` from footer & `.arc-who` from `SLIDE-02`; zero names on `S01–S12`; explicit handoff lines added in `slides-config.js` `notes` |
| 2 | صحبت سینا پرانرژی‌تر | `[x]` | Coaching cue added in `slides-config.js` (`S01, S02, S12, S13`) & `01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md §3` |
| 3 | نمایش بیشتر از قطعه و مدل صنعتی (+ prompts & NO slide split) | `[x]` | Generated & embedded `concept_chatter_lathe.jpg` (`S03`) + `concept_mirasa_exploded.jpg` (`S04`, clearly labeled AI concept); kept `S04` unsplit; wrote `MEDIA_AND_PROMPTS_GUIDE.md` with copy-paste photo/video prompts + verified YouTube refs |
| 4 | افزایش سایز لوگو بالا سمت چپ (+ حذف از پایین چپ، تمام‌رنگی، نگه‌داشتن لوگوهای دانشگاه، فقط Mark) | `[x]` | Removed `mirasa-mark.svg` from `#deck-logos` (kept UT/ENG as-is); full-color `mirasa-mark.svg` placed top-left (`168px` S01, `92px` S02–S12, `112px` S13) |
| 5 | ارائه ساقی یکنواخته، عامیانه‌تر باشه | `[x]` | Conversational coaching cues added in `S03` HUD notes & framework §3 |
| 6 | همه هیجانی‌تر صحبت کنن | `[x]` | Team-wide energy coaching in HUD notes & framework §3 |
| 7 | تهمینه بیش از حد هیجانی صحبت می‌کنه | `[x]` | Grounded/calm pacing coaching added in `S05–S06` HUD notes & framework §3 |
| 8 | محمد تمرین بیشتر و کار کردن روی کلمات | `[x]` | Key Persian number/term articulation drill added in `S09–S11` HUD notes & framework §3 |
| 9 | اضافه کردن اسم رقبا به ارائه | `[x]` | Explicit global brands on `S03` & `S07`: `سندویک (Sandvik)`، `سکو (Seco)`، `ایسکار (ISCAR)`، `کنامتال (Kennametal)`، `ماک (MAQ)`، `PZT Systems` |
| 10 | جابجایی اسلاید ۹ و ۱۰ و طرح گانت چارت | `[x]` | **Swapped!** `SLIDE-09` = Visual 6-track RTL Gantt Chart (`م۱–م۹ + م۱۰+`, Gate 1 & Gate 2); `SLIDE-10` = Cost Breakdown Table + Allocation Bar |
| 11 | شفاف‌تر کردن امور مالی، آوردن جدول از هزینه‌ها (+ creativity with visuals!) | `[x]` | `SLIDE-10` combines Hero KPI + animated 7-slice bar + 7-row/Subtotal/Total Booktabs Table (`4,640.4 MT`); `SLIDE-11` adds Funding Donut + Phase 3 leverage bar + Unit Economics strip |
| 12 | تنظیم خدمات پس از فروش | `[x]` | Dedicated 4-item package on `SLIDE-08`: 12-mo warranty, 6-mo periodic service, 24h/72h Tehran–Alborz SLA, free training + spare kit |
| 13 | حذف آزمایشگاه تهران به عنوان هزینه مفت (+ real lab costs) | `[x]` | Removed unconfirmed `5.68 B` claim; Row 5 re-priced at commercial/LabsNet rate (`49 hr × 4.50 MT/hr + 43.3 shop-eq + 0.92 hard = 281.5 MT`) |
| 14 | اضافه کردن چیزی که در قبال سرمایه‌گذاری به سرمایه‌گذار می‌رسد | `[x]` | `SLIDE-11` Deal Card: `25%` Preferred Seed Equity for `4.64 B` (`13.92 B` pre-money), milestone-gated (`0.99 → 3.65 B`), `~2.3×` conditional 3-yr base MOIC |
| 15 | اضافه کردن متن B2B و B2C به روش فروش | `[x]` | Dedicated side-by-side `B2B` (primary heavy industrial) vs. `B2C` (spares/kits & single-owner micro-workshops) panel on `SLIDE-05` |
| 16 | اضافه کردن هزینه تبلیغاتی به بودجه | `[x]` | Row 6 (`180.0 MT` = `45` content/brochure + `55` digital + `60` expo/3 demos + `20` ABM) added to `SLIDE-10` & mirrored on `SLIDE-09` Gantt |
| 17 | محدود کردن بازار به یک یا چند شهر یا منطقه | `[x]` | `SLIDE-06` beachhead narrowed to **Tehran & Alborz** (`~35–40%` target ≈ `14–28` agile shops; Shamsabad/Chahardangeh/Ghods/Fardis; Ministry of Industry `~17%` total Iran industry + `Rentech 561`, marked initial estimate) |
| 18 | تغییر اسلاید آخر با توجه به عکس (+ include BMC, merge S11+S12) | `[x]` | Added pure-Persian 9-block Osterwalder BMC (`SLIDE-12`, matching `Startup Comments/photo_2026-12-19_21-24-38.jpg`) & merged Closing + Team (`SLIDE-13`) |
| 19 | اسامی، اسلاید آخر با سمت (+ slogan; postpone brochure/letterhead/cards; fix `ابویی`; keep email; remove `.pptx`) | `[x]` | All 6 names + roles + IDs exclusively on `SLIDE-13` with **`ابویی`** verified; slogan **«تراشکاری پایدار، دقیق و بدون چتر»** added to `S01` & `S13`; `sharifi.s@ut.ac.ir` kept unchanged; `Pitch_Deck_Mirasa_Ph2.pptx` deleted; fixed `ابوعلی`→`ابویی` in `Meetings/Meeting_01_Summary.md` |

---

## 2. Verification Summary
- `[x]` `node --check` passed on `slides-config.js`, `deck.js`, `visuals.js`
- `[x]` Headless Chrome exported **13-page `960×540 pts` (`13.333×7.5 in`)** PDF directly to canonical `Mirasa_Pitch_Deck_Ph2.pdf` (duplicate `Mirasa_Pitch_Deck_Ph2_Updated.pdf` removed)
- `[x]` Live interactive headless Chrome CDP verification executed (`HTTP` + `file://`, all 6 Anjoman weights, step swaps on `S03`/`S04`, FRF slider + optimal reset, `←`/`→` RTL keys, `H` HUD RTL notes, `B` drawer layout, jump input, `0` console/image errors, `0` overflow across all 13 slides)
- `[x]` Visual pixel inspection performed on fresh rasterized PNGs + live Chrome screenshots covering all modified slides & overlays
- `[ ]` **Follow-up outside HTML scope:** Reconcile `4,640.4 MT` (Row 5 real lab `281.5 MT` + Row 6 ads `180.0 MT`) into `Phase 2/Deliverables/Financials/Financials.xlsx`, `RFB`, and `Market_Analysis` if those Phase 2 docs are ever re-submitted.
