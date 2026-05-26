from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Checkpoint:
    value: datetime

    def is_overdue(self, now: datetime) -> bool:
        return self.value < now

    def render(self) -> str:
        return self.value.strftime("%Y-%m-%d %H:%M")


@dataclass(frozen=True)
class ChatContext:
    chat_id: str
    title: str = "demo-chat"


@dataclass(frozen=True)
class UserContext:
    user_id: str
    username: str = "demo-user"
