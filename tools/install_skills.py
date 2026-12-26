#!/usr/bin/env python3
"""Link the project skills into the local Codex skills directory."""

import os
from pathlib import Path

SKILLS_ROOT = Path(__file__).resolve().parents[1] / "skills"


def main():
    configured_directory = os.environ.get("CODEX_SKILLS_DIR")
    install_root = (
        Path(configured_directory).expanduser()
        if configured_directory
        else Path.home() / ".codex" / "skills"
    )
    links = [
        (source, install_root / source.name)
        for source in sorted(SKILLS_ROOT.iterdir())
        if (source / "SKILL.md").is_file()
    ]
    for source, target in links:
        if target.is_symlink():
            if target.resolve() != source:
                target.unlink()
        elif target.exists():
            raise SystemExit(f"An existing skill is installed at {target}")

    install_root.mkdir(parents=True, exist_ok=True)
    for source, target in links:
        if not target.is_symlink():
            target.symlink_to(source, target_is_directory=True)
        print(f"{source.name} -> {target}")


if __name__ == "__main__":
    main()
