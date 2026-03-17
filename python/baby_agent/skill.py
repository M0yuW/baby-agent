from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class Skill:
    name: str
    content: str


def load_skills(dir_path: str) -> dict[str, Skill]:
    skills: dict[str, Skill] = {}
    base = Path(dir_path)
    if not base.exists():
        return skills
    for file in base.glob("*.md"):
        skills[file.stem] = Skill(name=file.stem, content=file.read_text(encoding="utf-8"))
    return skills
