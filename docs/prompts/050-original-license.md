# Pass 50 — Original license metadata

Status: Completed

Date: 2026-12-26

## Prompt

> please add an original.license field. rb-import should try to determine the mod license and record it there

## Outcome

- Added optional `--license` handling to import metadata and updated the
  `rb-import` skill to look for and record verified license identifiers.
- Added Costumes' CurseForge license value to its existing metadata.
- Temporary-index checks verified license recording, omission when unknown, and
  repeat-import preservation. `git diff --check` passed.
