# Pass 70 — Separate blocked status metadata

Status: Completed

Date: 2026-12-26

## Prompt

> ok, we're going to record the status of this one as 'status = blocked'. also add a 'comment' field with a one-line summary of the blocker you found. update our description of the state machine

The user clarified that `status` is separate from the lifecycle `state`.
For Spice of Fabric retain its current `state=converting`, add
`status=blocked`, and summarize the blocker in one line.

## Outcome

- Added `status=blocked` and a one-line blocker comment to Spice of Fabric.
  Its lifecycle remains `state=converting`.
- Updated the conversion skill and lifecycle record to distinguish lifecycle
  state from project disposition. Updated repeat-import guidance to preserve
  optional status and comment fields.
- Confirmed the metadata has the requested values and that the comment is
  a single line. `git diff --check` passed.
