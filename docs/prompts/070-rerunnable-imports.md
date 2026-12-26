# Pass 70 — Re-runnable imports

Status: Completed

Date: 2026-12-26

## Prompt

> also rb-import should be re-runnable on previously imported mods. it should just update missing metadata or reflect changes we've made in the tooling

## Outcome

- Updated `record-import` to fill missing metadata on a matching existing entry,
  while preserving populated metadata and the current lifecycle state.
- Kept conflicting CurseForge URL protection and added an `updated` status for
  entries that gained metadata. New and already-complete entries report
  `imported` and `existing` respectively.
- Updated the `rb-import` skill to document repeat-import behavior.
- Checks: `git diff --check` passed. No automated tests were run.
- Limitation: existing populated metadata is not refreshed when its upstream
  value changes; repeat imports only fill missing fields.
