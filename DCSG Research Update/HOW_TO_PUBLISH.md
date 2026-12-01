# Publish the research to GitHub

The ChatGPT GitHub integration returned **HTTP 403** when it tried to create a branch. Nothing from this package has been pushed.

## Windows instructions

1. Download and extract the complete ZIP.
2. Confirm you have a current local clone of `https://github.com/MonishECE/distance-constrained-subtraction-games`.
3. From PowerShell, go to this extracted folder and run:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\publish_research_branch.ps1 -RepositoryPath 'C:\path\to\distance-constrained-subtraction-games'
```

This **dry run** creates a local branch and stages additions. Review the staged files with `git diff --cached --stat` and `git diff --cached --name-only`.

4. To publish after review, finish the dry run with `git commit -m "docs(research): add reviewed Phase 7-11 supplements"` and `git push -u origin research/phase7-11-review-2026-11-28`.

**Alternative:** Start from a fresh clone, then run the script directly with `-Push`. It asks you to type `PUBLISH` before committing and pushing.

## Scope

All five phase supplements are kept intact inside `research/phase07` through `research/phase11`. They do not overwrite existing repository sources. Canonical integration and full paper compilation remain separate review tasks.

Do not push directly to `main`.
