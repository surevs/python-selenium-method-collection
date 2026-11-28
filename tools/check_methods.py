"""Check that every method named in the docs exists in the installed Selenium.

Each table follows a marker comment such as
``<!-- check: selenium.webdriver.common.alert.Alert -->``. The first column of
every table row under a marker must name an attribute of that class or module.
Run with ``python tools/check_methods.py``; it exits 1 and lists anything
Selenium no longer has, so stale docs fail CI instead of misleading readers.
"""

from __future__ import annotations

import importlib
import re
import sys
from pathlib import Path

import selenium

ROOT = Path(__file__).resolve().parent.parent
MARKER = re.compile(r"<!--\s*check:\s*([\w.]+)\s*-->")
FIRST_CELL = re.compile(r"^\|\s*`([A-Za-z_][\w]*)`")


def resolve(dotted: str) -> object:
    try:
        return importlib.import_module(dotted)
    except ModuleNotFoundError:
        module, _, name = dotted.rpartition(".")
        return getattr(importlib.import_module(module), name)


def main() -> int:
    missing: list[str] = []
    checked = 0
    for doc in sorted(ROOT.glob("*.md")):
        target = None
        target_name = ""
        for lineno, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), 1):
            if m := MARKER.search(line):
                target_name = m.group(1)
                target = resolve(target_name)
                continue
            if target is None or not (m := FIRST_CELL.match(line)):
                continue
            checked += 1
            if not hasattr(target, m.group(1)):
                missing.append(f"{doc.name}:{lineno}: {target_name} has no {m.group(1)!r}")
    print(f"selenium {selenium.__version__}: checked {checked} documented names")
    for item in missing:
        print(item)
    return 1 if missing or checked == 0 else 0


if __name__ == "__main__":
    sys.exit(main())
