# Pass 10 — Mod lifecycle state

Status: Completed

Date: 2026-12-26

## Prompt

> i'd like to track a 'state' for each mod. add a state field to mod.propeties. we'll need to define the state machine as we go. for now, states are 'imported' (after rb-import completes), 'converting' (rb-convert is in place), 'converted' (rb-convert is completed and tests pass).

When asked what qualifies a mod for converted if the upstream project has no automated tests, the user selected:

> Both loader builds plus a passing runtime smoke test on each loader

> Implement the plan.

## Outcome

- Added `state` to new index entries and backfilled Costumes as `imported`.
- Successful preparation writes `converting`. A verified checkpoint with build
  evidence writes `converted`. The skill records verification only after
  both loader builds and JAR checks pass and either the automated tests pass or,
  when none exist, both loaders pass a runtime smoke test.
- Exercised the lifecycle with a temporary local Git fixture. Verified repeat
  imports, failed preparation, blocked checkpoints, rejection of a verified
  checkpoint without build evidence, and completion with each type of test
  evidence. This checks state transitions and evidence recording. The fixture
  does not run Minecraft.

## Amendment — Separate project status

The user defined `status` as separate from the lifecycle `state`. The lifecycle
states remain `imported`, `converting`, and `converted`. Optional `status`
records project disposition, and optional `comment` gives a one-line explanation.
A blocked project can remain `state=converting` while its status is blocked.
