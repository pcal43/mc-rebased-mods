---
name: rb-import
description: Index a Minecraft Java mod from a CurseForge project URL for Rebased Mods. Use to record verified upstream metadata before a local conversion.
---

# Import a CurseForge mod

Work from the Rebased index root. Accept a CurseForge Minecraft mod URL and read
the canonical project page. If the URL points to the files or relations tab, use
the canonical project page for lookup.

1. Verify the display name, credited authors, public source repository, and
   license from the project's own metadata. Inspect the Source link first, then
   Issues, website, and relevant links in the project description when Source
   is absent or does not clearly identify the project repository. Follow these
   links to their destination and use a repository URL only when its connection
   to the mod is clear. Check the linked repository's license when CurseForge
   doesn't specify one. Use the
   newest release's Minecraft version only if the file metadata identifies a
   single version unambiguously. Record a license only when its name or
   identifier is verified. Leave unknown optional fields unset. When the public
   page is unavailable, use the official API if a key is already configured. If
   neither source can verify the name and canonical URL, report what is missing.
2. Run `python3 tools/rebased.py record-import <canonical-url> --name <display-name>`.
   Include `--author`, `--mc-version`, `--repo-url`, and `--license` only for
   verified values.
   Give multiple authors in one comma-separated value. New entries use the
   CurseForge slug with an `rb-` prefix, so `costumes` becomes `rb-costumes`.
   The command creates `mods/<imported-slug>/mod.properties` with
   `state=imported` and keeps the original CurseForge URL. Repeat imports
   preserve the existing entry's slug, state, status, comment, and metadata.
3. Report the imported slug and index path. If the source URL is unknown, tell the
   user that conversion needs `original.repo-url`. Cloning and loader migration
   belong to `rb-convert`.
