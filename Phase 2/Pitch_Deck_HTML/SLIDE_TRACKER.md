# Mirasa Pitch Deck — Slide-by-Slide Detailing & Build Tracker

> **Purpose:** Single source of truth tracking per-slide implementation inside `Phase 2/Pitch_Deck_HTML/presentation/`. Unbuilt slides automatically render as architectural placeholders from `js/slides-config.js` so the entire `18:00` (`20`-slide) deck is immediately navigable and rehearsable.

---

## 1. Current State Snapshot

| Field | Value |
| :--- | :--- |
| **Project** | Mirasa (`SAVD Set B`) — Phase 2 Minimalist White-Mode HTML Pitch Deck |
| **Branch** | `feat/pitch-deck-html` |
| **Core Slides Built** | `4 / 12` (`SLIDE-01`, `SLIDE-02`, `SLIDE-04`, `SLIDE-12`) |
| **Placeholders Active** | `16 / 20` (`SLIDE-03`, `05–11`, `B1–B8`) — auto-generated from `js/slides-config.js` |
| **Total Core Runtime** | `18:00` (`1,080 s` = `180 s` per member across all 6 founders) |
| **Design Baseline** | Pure `#FFFFFF` canvas, `>= 27px` (`20pt`) floor, `#Ours` corner logo & `Presenter • XX / 20` footer |

---

## 2. Master 20-Slide Status Matrix

Legend: `[ ]` Auto-generated Placeholder | `[~]` In Progress | `[x]` Built & Verified

| Index | Slide ID | Speaker (`Role`) | Budget (`Window`) | Archetype | Visual / Dynamic Element | Status | Notes |
| :---: | :--- | :--- | :---: | :--- | :--- | :---: | :--- |
| `01` | **`SLIDE-01`** | `S. Sharifi` (`CEO`) | `30 s` (`00:00–00:30`) | `.layout-cover` | Full-color `UT` + `ENG` + `Mirasa` logos, **Live 60fps Damping Wave Canvas** | `[x]` | Bottom-left logos hidden; footer `S. Sharifi • 01 / 20` visible |
| `02` | **`SLIDE-02`** | `S. Sharifi` (`CEO`) | `60 s` (`00:30–01:30`) | `.layout-agenda` | **Dynamic Manifest-Driven Agenda** (`window.MIRASA_SLIDES`) with live build-status dots | `[x]` | 3 progressive reveal pairs (`CPO/CTO` -> `CMO/CBDO` -> `COO/CEO`) |
| `03` | **`SLIDE-03`** | `S. Asadi` (`CPO`) | `180 s` (`01:30–04:30`) | `.layout-split` | Cantilever `L/D=8` chatter schematic (SVG) + 6 bullets | `[ ]` | Auto-placeholder active; ready for custom SVG build |
| `04` | **`SLIDE-04`** | `A. Navidi` (`CTO`) | `180 s` (`04:30–07:30`) | `.layout-split` | `SAVD_Longitudinal_Section.jpg` <-> **Interactive 2-DOF `M16×1.5` FRF Tuner (`80–240 Hz`)** | `[x]` | Hits `-78.2%` peak reduction (`6.06 -> 1.32 um/N`) at `0.29 turns` (`133.8 Hz`) |
| `05` | **`SLIDE-05`** | `T. Abouei` (`CMO`) | `90 s` (`07:30–09:00`) | `.layout-triad` | 3-Column `User / Buyer / Decision-Maker` triad + entry wedge | `[ ]` | Auto-placeholder active |
| `06` | **`SLIDE-06`** | `T. Abouei` (`CMO`) | `90 s` (`09:00–10:30`) | `.layout-split` | `chart_market_tam_sam_som.png` + `0/50` interview transparency | `[ ]` | Auto-placeholder active |
| `07` | **`SLIDE-07`** | `A. Kakavand` (`CBDO`) | `95 s` (`10:30–12:05`) | `.layout-matrix` | 5-row Booktabs Competitor Table (`>= 27px`) | `[ ]` | Auto-placeholder active |
| `08` | **`SLIDE-08`** | `A. Kakavand` (`CBDO`) | `85 s` (`12:05–13:30`) | `.layout-split` | `chart_cogs_localization_2bar.png` (`924.84 -> 485.28 MT`, `-47.5%`) | `[ ]` | Auto-placeholder active |
| `09` | **`SLIDE-09`** | `M. Besharat` (`COO`) | `95 s` (`13:30–15:05`) | `.layout-split` | `4,210.99 MT` (`20% COO`) stacked allocation bar + `Row 6 / FKM` exclusions | `[ ]` | Auto-placeholder active |
| `10` | **`SLIDE-10`** | `M. Besharat` (`COO`) | `85 s` (`15:05–16:30`) | `.layout-timeline` | 4-phase horizontal gate track (`Gate 1 M3: 909.59 MT` -> `Ph3`) | `[ ]` | Auto-placeholder active |
| `11` | **`SLIDE-11`** | `S. Sharifi` (`CEO`) | `60 s` (`16:30–17:30`) | `.layout-matrix` | 6-row Booktabs Founding Team Accountability Table | `[ ]` | Auto-placeholder active |
| `12` | **`SLIDE-12`** | `S. Sharifi` (`CEO`) | `30 s` (`17:30–18:00`) | `.layout-closing` | Centered `mirasa-logo.svg`, contact email & `CAST` lab | `[x]` | `data-hide-footer="true"` smoothly fades corner chrome (`.footer-faded`) |
| `13` | **`B1`** | `A. Navidi` (`CTO`) | `30 s` (`Q&A`) | `.layout-split` | `SAVD_Transverse_Section_AA.jpg` + `87.04%` inertia retention | `[ ]` | Backup auto-placeholder |
| `14` | **`B2`** | `M. Besharat` (`COO`) | `30 s` (`Q&A`) | `.layout-split` | `chart_cogs_localization_2bar.png` + `125%` severe stress | `[ ]` | Backup auto-placeholder |
| `15` | **`B3`** | `M. Besharat` (`COO`) | `30 s` (`Q&A`) | `.layout-split` | `chart_y1_cashflow_2curve.png` + 3-level Break-Even | `[ ]` | Backup auto-placeholder |
| `16` | **`B4`** | `A. Kakavand` (`CBDO`) | `30 s` (`Q&A`) | `.layout-triad` | `US3447402A` expired, `KM4X63/MAQ` FTO, `OFAC 2.00×` | `[ ]` | Backup auto-placeholder |
| `17` | **`B5`** | `S. Asadi` (`CPO`) | `30 s` (`Q&A`) | `.layout-matrix` | Radical Transparency (`0/12 TEST`, `0/50 INT`, pending RFQs) | `[ ]` | Backup auto-placeholder |
| `18` | **`B6`** | `A. Navidi` (`CTO`) | `30 s` (`Q&A`) | `.layout-split` | `Sims 2007` equations (`KaTeX`) + `chart_sld_2curve.png` / `chart_chatter_time_2curve.png` | `[ ]` | Backup auto-placeholder |
| `19` | **`B7`** | `S. Sharifi` (`CEO`) | `30 s` (`Q&A`) | `.layout-matrix` | `Ph1+2 (4,210.99 MT)` vs `Ph3 (11,438.28 MT)` & `FKM` exclusion | `[ ]` | Backup auto-placeholder |
| `20` | **`B8`** | `A. Navidi` (`CTO`) | `30 s` (`Q&A`) | `.layout-split` | `path1_fft_reduction.png` (`-61.2 dB`) & `path3_operator_tuning_curve.png` | `[ ]` | Backup auto-placeholder |
