---
name: github-sync
description: >-
  Use this skill to inspect, stage, commit, and push project changes to GitHub,
  ensuring local repositories stay cleanly synchronized with their remote counterparts.
---

# GitHub Sync Workflow

This skill outlines the step-by-step procedure to reliably track changes and synchronize the workspace with GitHub.

## 1. Inspect Status and Diffs
Before staging any files, inspect the current workspace state:
```bash
git status -s
git diff --stat
```

## 2. Verify `.gitignore`
Ensure temporary build artifacts, audio/video scratch files over 50MB, or compiler caches are not inadvertently tracked:
- LaTeX auxiliaries (`*.aux`, `*.fls`, `*.log`, `*.synctex.gz`)
- Python caches (`__pycache__/`, `*.pyc`)
- Office temporary lock files (`~$*`)

## 3. Stage and Commit
1. Stage modified and new relevant files:
   ```bash
   git add <target-files-or-all>
   ```
2. Commit with a concise, descriptive conventional message:
   ```bash
   git commit -m "<type>(<scope>): <summary of changes>"
   ```
   *(e.g., `feat(phase1): add active vibration cancellation proposal script`)*

## 4. Rebase and Push
1. Fetch and rebase to prevent divergent commit histories:
   ```bash
   git pull --rebase origin main
   ```
2. Push to the remote branch:
   ```bash
   git push origin main
   ```

## 5. Verification
Confirm clean working tree:
```bash
git status
```
