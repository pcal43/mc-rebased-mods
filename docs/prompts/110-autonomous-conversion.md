# Pass 110 — Reduce conversion confirmation prompts

Status: Completed

Date: 2026-12-26

## Prompt

> rb-convert is stopping to ask for confirmation to proceed frequently. i want it just make a first attempt to get a runnable mod without asking me every step of the way

## Outcome

- Updated `rb-convert` to proceed with its default project ID and target, use
  reasonable technical defaults, and continue independent work around blockers.
- Kept prompts for essential product decisions and cases where continuing risks
  overwriting user work or causing an external side effect.
- Checks: `git diff --check` passed. No automated tests were run.
- Limitation: target dependency or build failures can still prevent a runnable
  first attempt; the skill now requires reporting those concrete blockers.
