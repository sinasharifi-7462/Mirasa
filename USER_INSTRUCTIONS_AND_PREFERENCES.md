# User Instructions and Preferences — Mirasa Project

> **Authority & Priority Rule:** This document is the **primary go-to reference** for all instructions, identity details, workflow rules, and formatting preferences given by **Sina Sharifi** (`سینا شریفی`). Every agent working in this repository MUST read and obey this file before executing any task, and MUST update it immediately whenever commanded with new instructions or preferences.

---

## 1. User Identity & Contact Information

| Field | Value | Notes |
| :--- | :--- | :--- |
| **Full Name** | Sina Sharifi (`سینا شریفی`) | Team Lead / CEO |
| **Student ID** | `810603264` | University of Tehran |
| **Email** | `Sharifi.Sina@ut.ac.ir` | Authoritative email (replaces legacy `sharifi.s@ut.ac.ir` in older files) |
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

## 4. Project Scope, Branch & Exclusion Rules

1. **Active Working Branch:**
   - Work on the Git branch `phase2-and-ph1-rfp-fixes` for applying fixes to Phase 2 files (excluding the Pitch Deck) and fixing the Phase 1 RFP.
2. **Pitch Deck Strict Exclusion:**
   - **Do NOT touch, edit, regenerate, or alter anything related to the Pitch Deck** (`Phase 2/Deliverables/Pitch_Deck/` and `Phase 2/Pitch_Deck_Prep/`).

---

## 5. Naming, Terminology & Content Rules

1. **No `"Set B"` Mentions:**
   - Remove and avoid all mentions of `"Set B"` across deliverables, figures, tables, and summaries (it was an internal label from an earlier audit comparing two data sets). State the concrete baseline specifications (`D = 80.0 mm`, `L = 960.0 mm`, `L/D = 8`, `320.0 mm` shank, etc.) directly.
2. **Product & Brand Name is `Mirasa` (`میراسا`), NOT `SAVD`:**
   - Replace all mentions of `SAVD` with `Mirasa` / `میراسا` (including document codes, e.g., `RFB-MIRASA-1405-02`).
3. **Customer Interviews Empty for Now:**
   - Keep customer interviews empty (`0/50`) and honestly disclosed in all documents until field interviews are actually conducted. Never fabricate or invent interview results.

---

## 6. Change Log

| Date (Gregorian / Jalali) | Summary of Update |
| :--- | :--- |
| `2026-12-10` / `۱۴۰۵/۰۹/۱۹` | Initial creation: recorded Sina Sharifi's identity (`Sharifi.Sina@ut.ac.ir`, `+98 9139171345`), `/academic-documents` LaTeX-only PDF rule (never `.docx`), Markdown-first token-saving rule, active branch `phase2-and-ph1-rfp-fixes`, and strict Pitch Deck exclusion. |
| `2026-12-10` / `۱۴۰۵/۰۹/۱۹` | Added Naming, Terminology & Content Rules: ban all `"Set B"` and `"SAVD"` mentions (use `Mirasa` / `میراسا`), keep customer interviews empty (`0/50`) for now, and rebuild deliverables strictly via LaTeX -> PDF. |
