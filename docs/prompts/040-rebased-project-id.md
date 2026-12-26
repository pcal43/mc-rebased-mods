# Pass 40 — Rebased project ID

Status: Completed

Date: 2026-12-26

## Prompt

> please rename rebased.slug to 'id' in mod.properties. update the skills. the 'id' is the id of the mod rebasing project in general, not any specific repository.

Keep the existing rb-prefixed value for Costumes. The ID identifies the Rebased
mod project across repositories. Keep the existing conversion command-line
argument for compatibility.

## Outcome

- Renamed the metadata field to `id` in the Costumes entry and in conversion
  defaults, duplicate checks, and preparation updates.
- Updated the conversion skill to describe the saved project ID.
- Kept the existing `--rebased-slug` command-line option for compatibility.
- Verified the Costumes ID, default lookup, duplicate-ID rejection, and a
  successful prepare operation in a temporary index. No Minecraft build was
  needed for this metadata-only change.
