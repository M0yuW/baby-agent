from dataclasses import dataclass
import os


@dataclass(slots=True)
class AppConfig:
    base_url: str
    api_key: str
    model: str


def load_config() -> AppConfig:
    return AppConfig(
        base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
        api_key=os.getenv("OPENAI_API_KEY", ""),
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
    )
