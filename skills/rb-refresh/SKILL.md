---
name: rb-refresh
description: Refresh original metadata for every imported Minecraft mod indexed in Rebased Mods by rerunning the rb-import workflow.
---

# Refresh imported mod metadata

Work from the Rebased Mods index root. Refresh each immediate subdirectory under
`mods/` that contains a `mod.properties` file.

For each entry:

1. Read `original.curseforge-url`. If it is missing or invalid, record the slug
   and reason as a failure and continue to the next entry.
2. Rerun the metadata discovery and verification steps from `rb-import` for
   that URL. Inspect Source, Issues, website, and relevant description links
   when Source is absent or inconclusive. Follow links to their destinations
   and use a repository URL only when its connection to the mod is clear. Check
   the current project for display name, credited authors, license, and newest
   release Minecraft version when unambiguous. Only provide verified values.
3. Run `python3 tools/rebased.py record-import <canonical-url> --name
   <display-name>`, adding `--author`, `--mc-version`, `--repo-url`, and
   `--license` only for verified values. Use the existing entry's canonical
   project URL. The importer fills missing metadata and preserves populated
   metadata and project fields such as `id`, `state`, `status`, and `comment`.
4. Record whether the entry was updated or already complete. On lookup or
   command failure, record the slug and reason, then continue.

At the end, report counts and slugs for updated entries, already complete
entries, and failures with their reasons. Do not change conversion state or
project status as part of refresh.
