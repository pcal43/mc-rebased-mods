# Pass 0 — Rebased import and conversion

Status: Completed

Date: 2026-12-26

## Prompt

Implement the plan.

> one core thing is i need a set of tools for identifying, importing, and conveting mods to rebased. the current repository will serve as an index of metadata about where the rebased mods are and will house the tools. we should have a 'mods' directory, in which there is a subdirectory per rebased mod, and inside that will be a mod.propeties file with properties like 'original.repo-url' (original source repo url) or 'rebased.repo-url' (rebased fork/copy), 'original.author', 'original'mc-version' and so on. we'll flesh that out as we go.

> i already have some skills installed that are relevant - mc-update and mc-cleanup. these are for maintaining my own mods. update gets me to the next minecraft version and update enorces conventions on the mod. i'd like to develop some skills based on these that use the rb- prefix. for example, rb-convert should be able to take the raw, non-rebased mod, which might be on a very old mineraft version and on the forge mod loader, and convert it into a mod of the target format described by mc-update

Keep the Rebased skills in mc-rebased with the index and other tools.

> we should do all of the conversion work on local clones. we should have a working directory for doing this

Use a Git-ignored `.work/` directory at the project root.

> for now, I'd like to start with 2 skills - mc-import, which takes a url to a mod on curseforge and sets up a new metadata directory in the index with a basic mod.properties file, and a mc-convert which takes a rebased mod slug, creats (or reuses) the .work/mod-slug directory and clones (or pulls) the original.repo-url down and then tries to do the conversion.

> sorry, my mistake - the skills here should be called rb-import and rb-convert, as i mentioned earlier

> also, rb-convert needs to target a recent version of minecraft, since fabric didn't even exist on some of the old mineraft versions. i think we should just default to the latest release minecraft version (currently 26.4.1), but the skill should prompt for the target version (with the default). it should also synthesize a slug for the rebased mod. by convention, all rebased mods will be prefixed with rb-(mod name), where mod name is derived from the source mod name, but made all lower case. again, prompt with the default value but allow the user to interactively change it.

> i think it should be possible to determine a default slug prior to cloning the directory or creating the .work dir

> also, please read the note in ~/mc-mob-filter/AGENTS.md about keeping a minimal AGENTS.md file in this project and maintaining additional histotical context about prompts in a docs/ direcory. i'd like to follow that same process for this project

> i'd like to be able to store state about the conversion process so we can learn how to do subsequent conversions more effectively. a lot of transofmrations will be repeated from mod to mod. eventually we may have thousands of mods here. how do you suggest going about that?

Keep local checkpoints beside the clone under `.work/state/` and reviewed, reusable migration recipes under `recipes/`. Separate build from runtime evidence. Use the first verified port to capture a recipe. The user approved adding this to the plan.

> also please be sure to add a .gitignore to the project. see the one in mob-filter. also we need to add our .work directory to it

Use the Mob Filter ignore file as the baseline. Anchor generic output directories at the index root so a mod named `build` or `run` remains trackable.

## Amendment — 2026-12-26

> also, please add a simple Justfile. for now it should just have one recipe, 'install', which installs the skills on the local machine. see ~/dev/codex-config for a similar project

> also, in general, refer to this project as 'Rebased Mods'. i will rename the directory and repo accordingly

## Outcome

- Added both Rebased Mods skills and a Python helper for index records, prompts'
  defaults, local Git operations, and conversion checkpoints.
- The workspace blocked creating `.agents/skills/`. The checked-in skills
  live in `skills/`, and `just install` links them into the local Codex skills
  directory. Installation was tested with a temporary destination, an existing
  conflicting skill, and a checkout directory named Rebased Mods.
- Verified the ignore rules, both skill definitions, repeat imports, missing
  source URLs, slug collision handling, read-only defaults, clean fast-forwards,
  mismatched origins, and resumption with local work.
- Ported a synthetic Forge 1.12.2 server callback to Minecraft 26.4.1 in a
  disposable clone. Gradle 9.8.0 passed `:common:check :fabric:build
  :neoforge:build` and both JARs passed metadata and class checks. NeoForge
  needed a writable JVM temp directory in this sandbox. Captured the conversion
  in `recipes/forge-server-starting-event.md`. In-game startup remains unverified.
