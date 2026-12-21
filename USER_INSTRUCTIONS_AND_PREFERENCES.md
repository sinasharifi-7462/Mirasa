# User Instructions and Preferences — Mirasa Project

> **Authority & Priority Rule:** This document is the **primary go-to reference** for all instructions, identity details, workflow rules, and formatting preferences given by **Sina Sharifi** (`سینا شریفی`). Every agent working in this repository MUST read and obey this file before executing any task, and MUST update it immediately whenever commanded with new instructions or preferences.

---

## 1. User Identity & Contact Information

| Field | Value | Notes |
| :--- | :--- | :--- |
| **Full Name** | Sina Sharifi (`سینا شریفی`) | Team Lead / CEO |
| **Student ID** | `810603264` | University of Tehran |
| **Email** | `Sharifi.Sina@ut.ac.ir` | Authoritative email (replaces legacy `sharifi.s@ut.ac.ir` in older files; explicit exception: keep `sharifi.s@ut.ac.ir` as-is inside `Phase 2/Pitch_Deck_HTML/` per Section 4) |
| **Phone** | `+98 9139171345` | Authoritative contact phone |

---

## 2. Document Generation & Formatting Rules

1. **Mandatory Skill (`/academic-documents`):**
   - Always use the `/academic-documents` skill (`C:\Users\OpalStore\.gemini\config\skills\academic-documents\SKILL.md`) when creating, editing, typesetting, or validating any project document.
2. **LaTeX-Only PDF Workflow (Strict `.docx` Ban):**
   - Always generate documents in **LaTeX (XeLaTeX)** and compile to **PDF** using the `/academic-documents` verification workflow (`compile_and_verify.py`, targeting 0 fatal errors and 0 warnings).
   - **Never generate a Word (`.docx`) file.**

---

## 3. Markdown-First Token-Saving Rule

1. **Read `.md` Files First:**
   - Always read the Markdown (`.md`) counterpart of project documents instead of reading `.pdf` or `.docx` files directly, to avoid wasting tokens.
2. **Auto-Create Missing `.md` Counterparts:**
   - Whenever an active project file (`.pdf`, `.docx`, `.xlsx`, etc.) does not yet have a `.md` version describing all of its information, create a complete `.md` version of it first.
   - From that point forward, only consult the `.md` files when inspecting content.

---

## 4. Project Scope, Branch & Pitch Deck Rules (Updated `2026-12-19`)

1. **Active Working Branch:**
   - Work on **`main`** (`phase2-and-ph1-rfp-fixes` and `feat/pitch-deck-html` were merged into `main`).
2. **Active Pitch Deck Target (HTML Single Source of Truth):**
   - The earlier Pitch Deck exclusion is lifted for **`Phase 2/Pitch_Deck_HTML/`** and its directly related documents (`01_PRESENTATION_FRAMEWORK_AND_TIMELINE.md`, `02_DESIGN_SYSTEM_AND_SLIDE_GUIDELINES.md`, `JURY_QA_CHEATSHEET.md`, `MEDIA_AND_PROMPTS_GUIDE.md`, `SLIDE_BUILD_CHECKLIST.md`, `README.md`, and preview PDF `Mirasa_Pitch_Deck_Ph2.pdf`).
   - All edits target the **HTML deck**; the exported PDF (`Mirasa_Pitch_Deck_Ph2.pdf`) is strictly for previewing.
   - **PPTX Retired / Removed:** Do **not** sync or maintain legacy PowerPoint versions (`Phase 2/Deliverables/Pitch_Deck/Pitch_Deck_Mirasa_Ph2.pptx` was removed per user instruction on `2026-12-19`).
3. **Team Name, Email Exception & Branding Decisions:**
   - **Surname:** Tahmineh's surname is **`ابویی`** (fix any `ابوعلی` or alternate spellings).
   - **Pitch-Deck Email & `SLIDE-13` Team Card Override (Updated `2026-12-20`):** Keep **`sharifi.s@ut.ac.ir`** as Sina's email inside `SLIDE-13` (even though `Sharifi.Sina@ut.ac.ir` remains Sina's authoritative profile email in Section 1). On `SLIDE-13`, display **all 6 founders' UT emails directly in place of student IDs** (`sharifi.s@ut.ac.ir`, `besharat.m@ut.ac.ir`, `navidi.amirali@ut.ac.ir`, `asadi.s@ut.ac.ir`, `abouei.t@ut.ac.ir`, `kakavand.a@ut.ac.ir`) and **omit the standalone bottom CEO email pill**.
   - **Logos:** Keep UT and Faculty of Engineering logos as-is (bottom-left on content slides, top-right on cover). Remove the Mirasa logo from bottom-left and show a **large full-color Mirasa mark** (`mirasa-mark.svg`) at top-left on slides `01–12`; on `SLIDE-13`, reposition `mirasa-mark.svg` to the **center** inside a minimalist damped-wave-to-calm centerpiece matching `SLIDE-01` (no duplicate top-left logo on `SLIDE-13`).
   - **Slogan & Collateral:** Add only the slogan **«تراشکاری پایدار، دقیق و بدون چتر»** (brochure/letterhead/business cards postponed).
   - **Visual Media:** No CAD is currently available; use AI-generated industrial concept imagery (explicitly labeled as conceptual) and optional reference videos (see `Phase 2/Pitch_Deck_HTML/MEDIA_AND_PROMPTS_GUIDE.md`).
   - **Hidden Speaker Names:** Do not display presenter names on slides `01–12` or the footer; list all 6 founders + roles exclusively on `SLIDE-13` (names remain in the Presenter HUD).
   - **No `م.ت` Abbreviation & Billion/Million Scaling Rule (Updated `2026-12-20`):** Never use **`م.ت`** on Pitch Deck slides (it risks billion/million confusion); for any figure **`>= 1,000` million Toman**, always write **`میلیارد تومان`** / **`میلیارد`** (e.g., `۴.۶۴ میلیارد تومان`, `۳.۶۵ میلیارد`, `۳.۰۱ میلیارد`) instead of thousands of millions; use **`میلیون تومان`** / **`میلیون`** only for figures `< 1,000` million (`۹۸۵.۳ میلیون تومان`, `۷۷۳.۲ میلیون`, `۲۸۱.۵ میلیون`).
   - **Commercial Lab Framing (Added `2026-12-20`):** Price lab testing at commercial/LabsNet rates (`تعرفه آزاد`) per Mentor Rule #10, and **do not** state on slides that the team lacks access to the University lab (avoid «بدون آزمایشگاه رایگان دانشگاه» / «بدون رایگان دانشگاه» phrasing).
   - **Mandatory Mentor Guidelines & Refinement Tracker (Added `2026-12-20`):** Every agent/chat working on the Pitch Deck, slides, or rehearsal **must** read and strictly obey [`Phase 2/Pitch_Deck_HTML/MENTOR_GUIDELINES.md`](./Phase%202/Pitch_Deck_HTML/MENTOR_GUIDELINES.md) and track slide-by-slide 65" TV @ 7 m refinement progress in [`Phase 2/Pitch_Deck_HTML/SLIDE_REFINEMENT_CHECKLIST.md`](./Phase%202/Pitch_Deck_HTML/SLIDE_REFINEMENT_CHECKLIST.md).
4. **Mentor-Revised Financial Baseline (Live-Synced `2026-12-20`):**
   - `Financials.xlsx`, `Financials.md`, `RFB-Mirasa-1405-09.{tex,pdf,md}`, `Market_Analysis_Mirasa_Ph2.md`, and active reference docs are **NOW synchronized** to the mentor-revised live-formula 9-month cash budget of **`4,640.14 MT` (`$15,482.62`)** (`Ph1: 985.34 MT` + `Ph2: 3,654.81 MT`; Direct `3,866.98 MT` + `20% COO` reserve `773.16 MT`; Economic NRE `4,757.42 MT`; Row 5 commercial/LabsNet lab costs `281.49 MT` — unconfirmed `5,676.32 MT` free UT lab removed; Row 6 9-month marketing/ads `180.00 MT` + Ph3 `41.63 MT`; Phase 3 Pilot-10 `11,547.03 MT`; `25%` Preferred Seed Equity offer / `~2.33×` conditional 3-yr MOIC; FX `299,700 Toman/USD`).
   - All HTML slides (`SLIDE-08..12`) and `visuals.js` charts are now fully synchronized to the exact live `Financials.xlsx` baseline (`۴.۶۴ میلیارد`, `۹۸۵.۳ میلیون`, `۳.۶۵ میلیارد`, `۱۱.۵۵ میلیارد`), tracked inside [`SLIDE_REFINEMENT_CHECKLIST.md`](./Phase%202/Pitch_Deck_HTML/SLIDE_REFINEMENT_CHECKLIST.md). Legacy `.docx` files are intentionally left unedited per Section 2's strict `.docx` ban.

