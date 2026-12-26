# Pass 80 — Refresh imported metadata

Status: Completed

Date: 2026-12-26

## Prompt

> please add a $rb-refresh that iterates through the imported mods and updates the original metadata with any newly available information, either due to updates online or changes in our import process

## Material amendment

> it probably should just run rb-import again on each

## Outcome

- Added an `rb-refresh` skill that processes each indexed mod and reruns the
  metadata discovery and import workflow, continuing after individual failures.
- Refresh uses the existing repeat-import behavior, filling missing metadata
  while preserving populated values and conversion/project fields.
- Checks: `git diff --check` passed. No automated tests were run.
- Limitation: populated original metadata is not overwritten when upstream
  values change; refresh follows `rb-import`'s fill-missing behavior.
