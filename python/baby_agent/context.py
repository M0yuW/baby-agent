from dataclasses import dataclass


@dataclass(slots=True)
class ContextPolicy:
    max_messages: int = 20

    def apply(self, messages: list[dict]) -> list[dict]:
        if len(messages) <= self.max_messages:
            return messages
        head = messages[:2]
        tail = messages[-(self.max_messages - 2):]
        return head + tail
