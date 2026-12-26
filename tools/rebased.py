#!/usr/bin/env python3
"""Manage the Rebased index, local checkouts, and conversion checkpoints."""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"
SLUG_PATTERN = r"[a-z0-9]+(?:[-_][a-z0-9]+)*"
STAGES = ("prepared", "analyzed", "ported", "built", "verified", "blocked")


def checked_slug(value):
    if not re.fullmatch(SLUG_PATTERN, value) or value == "state":
        raise ValueError(f"Invalid or reserved index slug: {value}")
    return value


def safe_path(*parts):
    """Keep writes in the index even when a checkout path was replaced."""
    path = ROOT
    for part in parts:
        path /= part
        if path.is_symlink():
            raise ValueError(f"Refusing to use symlink {path.relative_to(ROOT)}")
    return path


def index_path(slug):
    return safe_path("mods", checked_slug(slug), "mod.properties")


def read_properties(path):
    properties = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith(("#", "!")):
            continue
        key, separator, value = line.partition("=")
        if separator:
            properties[key.strip()] = value.strip()
    return properties


def property_line(key, value):
    if not value.strip() or "\n" in value or "\r" in value:
        raise ValueError(f"{key} must be a nonempty single-line value")
    return f"{key}={value.strip()}\n"


def atomic_write(path, content, *, replace=True):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, delete=False
    ) as temporary:
        temp_path = Path(temporary.name)
    try:
        temp_path.write_text(content, encoding="utf-8")
        if replace:
            os.replace(temp_path, path)
        else:
            os.link(temp_path, path)
    finally:
        temp_path.unlink(missing_ok=True)


def import_mod(args):
    url = urlsplit(args.url)
    match = re.fullmatch(r"/minecraft/mc-mods/([^/]+)(?:/[^/]*)*/?", url.path)
    if (
        url.scheme != "https"
        or url.netloc.lower() not in {"curseforge.com", "www.curseforge.com"}
        or match is None
    ):
        raise ValueError("Use a CurseForge Minecraft mod project URL")
    source_slug = checked_slug(match[1])
    canonical = f"https://www.curseforge.com/minecraft/mc-mods/{source_slug}"
    slug = source_slug if source_slug.startswith("rb-") else f"rb-{source_slug}"
    path = index_path(slug)
    if slug != source_slug and not path.exists():
        legacy_path = index_path(source_slug)
        if (
            legacy_path.is_file()
            and read_properties(legacy_path).get("original.curseforge-url") == canonical
        ):
            slug, path = source_slug, legacy_path
    property_line("original.name", args.name)
    values = {
        "state": "imported",
        "original.curseforge-url": canonical,
        "original.name": args.name,
        "original.author": args.author,
        "original.mc-version": args.mc_version,
        "original.repo-url": args.repo_url,
        "original.license": args.license,
    }
    additions = "".join(property_line(key, value) for key, value in values.items() if value)
    try:
        atomic_write(path, additions, replace=False)
        status = "imported"
    except FileExistsError:
        existing = read_properties(path)
        if existing.get("original.curseforge-url") != canonical:
            raise ValueError(f"Index slug {slug} already belongs to another project") from None
        missing = {
            key: value for key, value in values.items()
            if value and not existing.get(key)
        }
        if missing:
            with path.open("a", encoding="utf-8") as entry:
                for key, value in missing.items():
                    entry.write(property_line(key, value))
            status = "updated"
        else:
            status = "existing"
    return {
        "imported_slug": slug,
        "path": str(path),
        "status": status,
        "source_available": bool(read_properties(path).get("original.repo-url")),
    }


def latest_release():
    try:
        with urlopen(MANIFEST, timeout=12) as response:
            return json.load(response)["latest"]["release"], None
    except (URLError, TimeoutError, ValueError, KeyError, TypeError) as error:
        return None, str(error)


def conversion_defaults(args):
    path = index_path(args.slug)
    properties = read_properties(path)
    fallback = args.slug.removeprefix("rb-").replace("_", "-")
    name = properties.get("original.name") or fallback
    normalized = unicodedata.normalize("NFKD", name.casefold())
    ascii_name = normalized.encode("ascii", "ignore").decode("ascii")
    suffix = re.sub(r"[^a-z0-9]+", "-", ascii_name).strip("-") or fallback
    target, lookup_error = latest_release()
    return {
        "properties": properties,
        "default_rebased_slug": properties.get("id") or f"rb-{suffix}",
        "default_minecraft_target": target,
        "target_lookup_error": lookup_error,
    }


def validate_rebased_slug(imported_slug, rebased_slug):
    if not re.fullmatch(r"rb-[a-z0-9]+(?:-[a-z0-9]+)*", rebased_slug):
        raise ValueError("Use an rb- slug with lowercase letters, digits, and single hyphens")
    for path in safe_path("mods").glob("*/mod.properties"):
        if path.parent.name == imported_slug:
            continue
        existing = safe_path("mods", path.parent.name, "mod.properties")
        if read_properties(existing).get("id") == rebased_slug:
            raise ValueError(f"{rebased_slug} is already assigned to {path.parent.name}")


def update_properties(path, values):
    original = path.read_text(encoding="utf-8")
    lines = original.splitlines(keepends=True)
    for key, value in values.items():
        updated = property_line(key, value)
        matches = [
            i for i, line in enumerate(lines)
            if line.partition("=")[0].strip() == key
        ]
        if len(matches) > 1:
            raise ValueError(f"Multiple {key} entries in {path}")
        if matches:
            lines[matches[0]] = updated
        else:
            if lines and not lines[-1].endswith("\n"):
                lines.append("\n")
            lines.append(updated)
    content = "".join(lines)
    if content != original:
        atomic_write(path, content)


def git(path, *arguments, check=True):
    result = subprocess.run(
        ["git", "-C", str(path), *arguments], capture_output=True, text=True
    )
    if check and result.returncode:
        raise ValueError(result.stderr.strip() or f"Git failed: {arguments[0]}")
    return result


def refresh_checkout(path, source):
    if not path.exists():
        git(path.parent, "clone", "--", source, str(path))
        return ["Cloned upstream"]

    top_level = git(path, "rev-parse", "--show-toplevel").stdout.strip()
    origin = git(path, "config", "--local", "--get", "remote.origin.url").stdout.strip()
    if Path(top_level).resolve() != path or origin != source:
        raise ValueError(f"{path} is not the expected local clone of {source}")

    fetch = git(path, "fetch", "origin", check=False)
    if fetch.returncode:
        return [f"Fetch failed. Using the existing clone. {fetch.stderr.strip()}"]
    tracking = git(path, "rev-parse", "--symbolic-full-name", "@{upstream}", check=False)
    if tracking.returncode or not tracking.stdout.startswith("refs/remotes/origin/"):
        return ["Fetched upstream. The current branch does not track origin."]
    if git(path, "status", "--porcelain").stdout:
        return ["Fetched upstream. Preserved uncommitted work without fast-forwarding."]
    merge = git(path, "merge", "--ff-only", "@{upstream}", check=False)
    if merge.returncode:
        return [f"Fetched upstream. Could not fast-forward. {merge.stderr.strip()}"]
    return [merge.stdout.strip() or "Upstream is up to date."]


def checkpoint_path(slug):
    return safe_path(".work", "state", f"{checked_slug(slug)}.json")


def save_checkpoint(path, state):
    atomic_write(path, json.dumps(state, indent=2, ensure_ascii=False) + "\n")


def prepare_conversion(args):
    path = index_path(args.slug)
    properties = read_properties(path)
    source = properties.get("original.repo-url")
    if not source:
        raise ValueError(f"Set original.repo-url in {path} before conversion")
    validate_rebased_slug(args.slug, args.rebased_slug)
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)+", args.target):
        raise ValueError("Use an exact Minecraft release, such as 26.4.1")
    if not Path(source).is_absolute() and not (
        urlsplit(source).scheme in {"https", "http", "ssh", "git", "file"}
        or re.fullmatch(r"[^@:/\s]+@[^:/\s]+:.+", source)
    ):
        raise ValueError("original.repo-url must be a Git URL or an absolute local path")

    checkout = safe_path(".work", args.slug)
    state_path = checkpoint_path(args.slug)
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {"runs": []}
    checkout.parent.mkdir(parents=True, exist_ok=True)
    messages = refresh_checkout(checkout, source)
    head = git(checkout, "rev-parse", "HEAD").stdout.strip()
    upstream = git(checkout, "merge-base", "HEAD", "@{upstream}", check=False)
    if upstream.returncode:
        upstream = git(checkout, "merge-base", "HEAD", "refs/remotes/origin/HEAD", check=False)
    revision = upstream.stdout.strip() or None

    selection = {
        "original_repo": source,
        "upstream_revision": revision,
        "minecraft_target": args.target,
        "rebased_slug": args.rebased_slug,
    }
    runs = state["runs"]
    if not runs or any(runs[-1].get(key) != value for key, value in selection.items()):
        runs.append({**selection, "events": []})
    run = runs[-1]
    if not run["events"]:
        run["events"].append({"stage": "prepared", "head": head, "notes": messages})
    run["checkout_head"] = head
    state["imported_slug"] = args.slug

    save_checkpoint(state_path, state)
    update_properties(path, {"id": args.rebased_slug, "state": "converting"})
    return {
        "checkout": str(checkout),
        "checkpoint": str(state_path),
        "git": messages,
        "conversion": run,
    }


def record_checkpoint(args):
    if args.stage == "verified" and not any(check.strip() for check in args.build):
        raise ValueError("A verified checkpoint requires passing build evidence in --build")
    path = checkpoint_path(args.slug)
    state = json.loads(path.read_text(encoding="utf-8"))
    run = state["runs"][-1]
    checkout = safe_path(".work", args.slug)
    event = {
        "stage": args.stage,
        "head": git(checkout, "rev-parse", "HEAD").stdout.strip(),
        "notes": args.note,
        "build_checks": args.build,
        "runtime_checks": args.runtime,
    }
    run["events"].append(event)
    save_checkpoint(path, state)
    if args.stage == "verified":
        update_properties(index_path(args.slug), {"state": "converted"})
    return event


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    importer = commands.add_parser("record-import", help="Record verified CurseForge metadata")
    importer.add_argument("url")
    importer.add_argument("--name", required=True)
    for field in ("author", "mc-version", "repo-url", "license"):
        importer.add_argument(f"--{field}")
    importer.set_defaults(handler=import_mod)

    defaults = commands.add_parser("defaults", help="Read the index and propose conversion inputs")
    defaults.add_argument("slug")
    defaults.set_defaults(handler=conversion_defaults)

    prepare = commands.add_parser("prepare", help="Prepare after the user confirms both inputs")
    prepare.add_argument("slug")
    prepare.add_argument("--rebased-slug", required=True)
    prepare.add_argument("--target", required=True)
    prepare.set_defaults(handler=prepare_conversion)

    checkpoint = commands.add_parser("checkpoint", help="Record conversion progress and evidence")
    checkpoint.add_argument("slug")
    checkpoint.add_argument("stage", choices=STAGES)
    for field in ("note", "build", "runtime"):
        checkpoint.add_argument(f"--{field}", action="append", default=[])
    checkpoint.set_defaults(handler=record_checkpoint)

    args = parser.parse_args()
    try:
        print(json.dumps(args.handler(args), indent=2, ensure_ascii=False))
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
