"""Check maintained Markdown file targets; historical input narratives are excluded."""

from __future__ import annotations

import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
files = [*root.glob("*.md"), *(root / "docs").rglob("*.md"), *(root / "benchmarks").glob("*.md")]
failures = []
references = 0
for file in files:
    text = file.read_text(encoding="utf-8")
    for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
        link = match.group(1)
        if link.startswith(("http:", "https:", "#", "mailto:")):
            continue
        target = (file.parent / link.split("#")[0]).resolve()
        references += 1
        if not target.is_relative_to(root) or not target.exists():
            failures.append(f"{file.relative_to(root)}: {link}")
if failures:
    raise SystemExit("Broken maintained documentation links:\n" + "\n".join(failures))
print(f"Verified {references} local references across {len(files)} maintained Markdown documents")
