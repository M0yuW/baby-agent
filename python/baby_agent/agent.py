from dataclasses import dataclass
from typing import Callable

from .context import ContextPolicy
from .llm import build_client
from .tools import LocalTools


@dataclass(slots=True)
class AgentEvent:
    kind: str
    text: str


class Agent:
    def __init__(self, config, system_prompt: str, tools: LocalTools | None = None, policy: ContextPolicy | None = None):
        self.client = build_client(config)
        self.model = config.model
        self.system_prompt = system_prompt
        self.tools = tools or LocalTools()
        self.policy = policy or ContextPolicy()

    def run(self, query: str, on_event: Callable[[AgentEvent], None] | None = None) -> str:
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": query},
        ]
        messages = self.policy.apply(messages)
        if on_event:
            on_event(AgentEvent("thinking", "calling model"))
        resp = self.client.chat.completions.create(model=self.model, messages=messages)
        text = resp.choices[0].message.content or ""
        if on_event:
            on_event(AgentEvent("final", text))
        return text
