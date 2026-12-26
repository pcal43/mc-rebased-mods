# Pass 90 — Broaden source URL discovery

Status: Completed

Date: 2026-12-26

## Prompt

> my expectation was that rb-import would find more source urls per earlier prompts. for example, the source for rb-rebalance is discoverable by following the issues link on the curseforge page. please investigate why rb-import (or rb-refresh) is not figuring this out and adding the source url.

## Outcome

- Expanded `rb-import` and `rb-refresh` guidance to follow Issues, website, and
  relevant description links when the Source link is absent or inconclusive.
- Added the verified ReBalance repository URL to `mods/rb-rebalance/mod.properties`.
- Checks: confirmed the CurseForge Issues link resolves to the ReBalance GitHub
  repository; `git diff --check` passed.
- Limitation: populated `original.*` values remain unchanged during refresh.
