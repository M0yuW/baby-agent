from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class FileMemory:
    path: Path

    def load(self) -> str:
        if not self.path.exists():
            return ""
        return self.path.read_text(encoding="utf-8")

    def save(self, content: str) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(content, encoding="utf-8")
