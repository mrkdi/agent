from __future__ import annotations

import pathlib
import sys


def _ensure_src_on_path() -> None:
    project_root = pathlib.Path(__file__).resolve().parent
    src_dir = project_root / "src"
    if src_dir.exists():
        sys.path.insert(0, str(src_dir))


def main() -> None:
    _ensure_src_on_path()
    from longraph_demon.cli import main as cli_main

    cli_main()


if __name__ == "__main__":
    main()
