---
name: rb-convert
description: Convert an indexed Rebased mod to current Minecraft on Fabric and NeoForge. Use for first-time ports from legacy Forge and to resume interrupted local conversions.
---

# Convert an indexed mod

Start in the Rebased index. Accept the imported slug, which identifies
`mods/<imported-slug>/mod.properties` and the local checkout.

## Start with defaults and proceed

1. Run `python3 tools/rebased.py defaults <imported-slug>`. It reads the index,
   derives the default Rebased slug from `original.name` (or uses the saved
   `id`), and reads `latest.release` from Mojang's Java manifest.
   If the manifest is unavailable, use the most recent stable release you can
   verify from Mojang's published version metadata. If no stable release can be
   verified, report the concrete blocker and continue any independent analysis.
   If the source URL is missing, explain that the index entry needs
   `original.repo-url` and stop source-dependent work.
2. Use the saved `id` or derived Rebased slug and latest release as defaults.
   Proceed with both without asking for confirmation. The user may supply
   overrides. The Rebased slug is the distribution slug.
   Preserve the upstream loader mod ID, registry IDs, and data namespaces. Verify
   the chosen release and compatible Fabric Loader, NeoForge, build plugins,
   and Java from published metadata. Prefer stable tooling. Use prerelease
   tooling when it is the only compatible path, and record that choice. If a
   target dependency is unavailable, report the specific incompatibility and
   continue any independent work rather than asking the user to pick a version.
3. Run
   `python3 tools/rebased.py prepare <imported-slug> --rebased-slug <rb-slug> --target <release>`.
   It validates slug uniqueness, prepares or refreshes `.work/<imported-slug>/`,
   saves the checkpoint, and then stores the chosen slug and `state=converting`
   in the index. A successful preparation starts or resumes conversion, including
   for a previously converted mod. On a slug collision, try a deterministic
   suffix such as `-rebased`, then `-rebased-2` until the helper accepts a unique
   slug, and record the selected ID. Inspect fetch or fast-forward limitations
   and continue from the local checkout when safe. Ask only when resolving an
   ambiguity would risk overwriting user work or requires a product decision.

## Port and verify

- Work in the local clone. Inspect Git status, repository instructions, build
  files, loader metadata, resources, and tests. Inventory behaviors, entry
  points, Forge-specific registrations and events, mixins, dependencies,
  identifiers, and persisted data formats. If the local clone contains work for
  a different target, explain the mismatch before retargeting that work.
- Use `~/dev/mc-mob-filter` as the reference for the `common`, `fabric`, and
  `neoforge` modules when available. If it is unavailable, follow the layout
  guidance in the installed `mc-cleanup` skill and published target-version
  documentation. Apply `mc-update`'s target-version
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
- Make reasonable technical choices and keep moving through reversible local
  implementation steps without asking for approval at each stage. If one path
  is blocked, investigate a practical alternative and continue independent work.
  Ask only for an essential product decision that cannot be inferred safely, or
  when continuing could overwrite user work or cause an external side effect.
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
