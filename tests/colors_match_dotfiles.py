#!/usr/bin/env python3
"""このリポジトリの色が、dotfilesの現物と一致するかを確かめる。

dotfilesの置き場は環境変数`NOCTURNALZONE_DOTFILES`（既定は`~/nocturnalzone/dotfiles`）。
終了コード: 0=一致、1=不一致、2=dotfilesが見つからない。
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

REPOSITORY_THEME = Path(__file__).resolve().parent.parent / "nocturnalzone-dark-v3.json"
SOURCE_THEME = Path(".pi/agent/themes/nocturnalzone-dark-v3.json")
DEFAULT_DOTFILES = Path("nocturnalzone") / "dotfiles"


def colors(path: Path) -> dict[str, object]:
    theme = json.loads(path.read_text(encoding="utf-8"))
    found: dict[str, object] = {}
    for section in ("vars", "export"):
        for key, value in (theme.get(section) or {}).items():
            found[f"{section}.{key}"] = value
    found["name"] = theme.get("name")
    found["appearance"] = theme.get("appearance")
    return found


def source_theme() -> Path:
    configured = os.environ.get("NOCTURNALZONE_DOTFILES")
    root = Path(configured) if configured else Path.home() / DEFAULT_DOTFILES
    return root / SOURCE_THEME


def main() -> int:
    source = source_theme()
    if not source.is_file():
        print(f"dotfilesに見つかりません: {source}", file=sys.stderr)
        return 2
    repository_colors = colors(REPOSITORY_THEME)
    source_colors = colors(source)
    if repository_colors == source_colors:
        print(f"{len(repository_colors)}項目が一致しました: {source}")
        return 0
    for key in sorted(set(repository_colors) | set(source_colors)):
        if repository_colors.get(key) == source_colors.get(key):
            continue
        print(
            f"違う値: {key}: "
            f"リポジトリ={repository_colors.get(key)} "
            f"現物={source_colors.get(key)}",
            file=sys.stderr,
        )
    return 1


if __name__ == "__main__":
    sys.exit(main())
