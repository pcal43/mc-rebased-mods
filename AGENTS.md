# Rebased Mods

This repository indexes Minecraft mod preservation ports. Track metadata in
`mods/<imported-slug>/mod.properties`. Keep mod clones and conversion
checkpoints under the ignored `.work/` directory.

Run `just install` to make both skills available in local Codex. Read [rb-import](skills/rb-import/SKILL.md) for importing CurseForge projects
and [rb-convert](skills/rb-convert/SKILL.md) for converting an indexed mod.
Review applicable migration recipes in [recipes](recipes/README.md).

Before substantial implementation, archive the substantive user prompt in
`docs/prompts/` using the next three-digit pass number in increments of ten.
Preserve the original wording. Record material amendments separately and finish
each entry with the outcome, checks, and remaining limitations.
