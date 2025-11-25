import re
from typing import Set


def slugify(title: str) -> str:
    s = title.lower()
    s = re.sub(r"[^a-z0-9-]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    if not s:
        s = "post"
    return s

def unique_slug(base: str, existing: Set[str]) -> str:
    if base not in existing:
        return base
    i = 2
    while True:
        candidate = f"{base}-{i}"
        if candidate not in existing:
            return candidate
        i += 1
