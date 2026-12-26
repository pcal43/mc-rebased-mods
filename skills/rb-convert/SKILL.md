---
name: rb-convert
description: Convert an indexed Rebased mod to current Minecraft on Fabric and NeoForge. Use for first-time ports from legacy Forge and to resume interrupted local conversions.
---

# Convert an indexed mod

Start in the Rebased index. Accept the imported slug, which identifies
`mods/<imported-slug>/mod.properties` and the local checkout.

## Confirm inputs before writing

1. Run `python3 tools/rebased.py defaults <imported-slug>`. It reads the index,
   derives the default Rebased slug from `original.name` (or uses the saved
   `id`), and reads `latest.release` from Mojang's Java manifest.
   If the manifest is unavailable, ask for an exact release. If the source URL
   is missing, explain that the index entry needs `original.repo-url`.
2. Prompt for both the Rebased slug and the Minecraft target. Show the defaults
   when available and accept overrides. The Rebased slug is the distribution slug.
   Preserve the upstream loader mod ID, registry IDs, and data namespaces. Verify
   the chosen release and compatible Fabric Loader, NeoForge, build plugins,
   and Java from published metadata before proceeding. For an unsupported target,
   explain the missing tool or loader and ask for another release. Follow the
   user's preference for prerelease tooling if only prerelease support exists.
3. After both inputs are confirmed, run
   `python3 tools/rebased.py prepare <imported-slug> --rebased-slug <rb-slug> --target <release>`.
   It validates slug uniqueness, prepares or refreshes `.work/<imported-slug>/`,
   saves the checkpoint, and then stores the chosen slug and `state=converting`
   in the index. A successful preparation starts or resumes conversion, including
   for a previously converted mod. If it reports a slug collision, ask for
   another slug. Review any fetch or fast-forward limitation before using the
   existing clone.

## Port and verify

- Work in the local clone. Inspect Git status, repository instructions, build
  files, loader metadata, resources, and tests. Inventory behaviors, entry
  points, Forge-specific registrations and events, mixins, dependencies,
  identifiers, and persisted data formats. If the local clone contains work for
  a different target, explain the mismatch before retargeting that work.
- Use `~/dev/mc-mob-filter` as the reference for the `common`, `fabric`, and
  `neoforge` modules. If that checkout is unavailable, ask for the reference
  checkout. Apply `mc-cleanup`'s layout guidance and `mc-update`'s target-version
  compatibility and verification guidance. Adapt these conventions directly to
  the confirmed target. Old Forge projects may lack both modern loaders at the
  source version. Keep shared code and resources in common and bundle them in
  both artifacts. Use loader-specific entry points and adapters for behavior
  that requires them.
- Read matching recipes under `recipes/` in the index. Check the exact inputs
  and target before using a recipe. Resolve incompatible code and resource
  formats against target-version sources and documentation. Preserve original
  gameplay, identities, data, assets, and attribution where feasible. Record
  behavior that could not be preserved or verified.
- Build both loader JARs, run existing tests, inspect the JARs for correct
  loader metadata and shared content, and run feasible smoke or gameplay tests
  in disposable worlds. Use the project's ordinary build tasks. Inspect the
  diff and run `git diff --check`. Leave verified changes and artifacts local.

## Record progress and share what was learned

From the index, run `python3 tools/rebased.py checkpoint <imported-slug> <stage>`
at meaningful boundaries such as `analyzed`, `ported`, and `built`. Add
repeatable `--note`, `--build`, and `--runtime` arguments for fixes, blockers,
commands, and outcomes. A verified checkpoint sets `state=converted`.

Record `verified` only after both loader builds and JAR checks pass and the
project's automated tests pass. If the project has no automated tests, require
a passing runtime smoke test on both Fabric and NeoForge. Include passing
build and JAR results in `--build`, along with automated test results when
available. Record both smoke results separately in `--runtime` when using
the smoke-test path. Record `blocked` if a required check fails or cannot run.
The mod stays at `state=converting`. The lifecycle `state` tracks import and
conversion progress. Optional `status` records project disposition such as
`blocked`, and `comment` explains that status in one line. A blocked conversion
can therefore have `state=converting` and `status=blocked`.

On a rerun, inspect prior events and the current source before relying on previous
verification. Recheck affected steps after source revisions, target changes,
or local edits. Report known results, artifact locations, unresolved blockers,
and any reusable recipe candidates. Describe the matching source pattern, the
transformation, and the evidence so the candidate can be reviewed for `recipes/`.
