from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class Snippet:
    path: str
    content: str


def naive_search(root: str, query: str, limit: int = 5) -> list[Snippet]:
    results: list[Snippet] = []
    for p in Path(root).rglob("*.md"):
        text = p.read_text(encoding="utf-8", errors="ignore")
        if query.lower() in text.lower():
            results.append(Snippet(path=str(p), content=text[:400]))
        if len(results) >= limit:
            break
    return results
