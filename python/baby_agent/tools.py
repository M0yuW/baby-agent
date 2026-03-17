from dataclasses import dataclass
from pathlib import Path
import subprocess


@dataclass(slots=True)
class ToolCall:
    name: str
    args: dict


class LocalTools:
    def read(self, path: str) -> str:
        return Path(path).read_text(encoding="utf-8")

    def write(self, path: str, content: str) -> str:
        Path(path).write_text(content, encoding="utf-8")
        return f"written: {path}"

    def bash(self, command: str) -> str:
        out = subprocess.run(command, shell=True, check=False, text=True, capture_output=True)
        return f"$ {command}\n{out.stdout}{out.stderr}".strip()
