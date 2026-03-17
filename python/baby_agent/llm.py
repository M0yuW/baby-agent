from openai import OpenAI

from .config import AppConfig


def build_client(config: AppConfig) -> OpenAI:
    return OpenAI(base_url=config.base_url, api_key=config.api_key)
