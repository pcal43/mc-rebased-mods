---
name: rb-import
description: Index one or more Minecraft Java mods from CurseForge project URLs for Rebased Mods. Use to record verified upstream metadata before a local conversion.
---

# Import CurseForge mods

Work from the Rebased index root. Accept one CurseForge Minecraft mod URL or a
space-separated list of URLs. Process each URL independently. If a URL points to
the files or relations tab, use its canonical project page for metadata lookup
and the project's CurseForge Files tab for release lookup.

For each URL:

1. Verify the display name, credited authors, public source repository, and
   license from the project's own metadata. Check all project links that could
   identify the source repository, including Source, Issues, website, and links
   in the description. Follow each useful link to its destination; for example,
   an Issues link may point to a GitHub repository's `/issues` page, whose
   repository root is the source URL. Record a repository only when the link
   clearly belongs to this mod. Check the linked repository's license when
   CurseForge doesn't specify one. Inspect the CurseForge Files tab, identify
   the newest release file, and record its
   Minecraft version only when that file identifies a single version
   unambiguously. If the newest file lists multiple versions or its version
   cannot be verified, leave `original.mc-version` unset and report why. Record
   a license only when its name or identifier is verified. Leave unknown
   optional fields unset. When the public page is unavailable, use the official
   API if a key is already configured. If
   neither source can verify the name and canonical URL, report what is missing
   for that URL and continue with the remaining URLs.
2. Run `python3 tools/rebased.py record-import <canonical-url> --name <display-name>`.
   Include `--author`, `--mc-version`, `--repo-url`, and `--license` only for
   verified values. Give multiple authors in one comma-separated value. New
   entries use the CurseForge slug with an `rb-` prefix, so `costumes` becomes
   `rb-costumes`. The command creates `mods/<imported-slug>/mod.properties`
   with `state=imported` and keeps the original CurseForge URL. Repeat imports
   keep the existing slug, populated metadata, and state, while filling missing
   verified metadata fields. The importer reports whether an entry was
   imported, updated, or already complete.
3. Report the imported slug and index path for each successful import. If a
   source URL is unknown, tell the user that conversion needs
   `original.repo-url`. Cloning and loader migration belong to `rb-convert`.

After processing the list, summarize successful imports and any URLs that could
not be verified or recorded.
