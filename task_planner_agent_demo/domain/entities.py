from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from task_planner_agent_demo.domain.value_objects import (
    ChatContext,
    Checkpoint,
    UserContext,
)


@dataclass(frozen=True)
class Task:
    id: int
    title: str
    checkpoint: Checkpoint
    user: UserContext
    chat: ChatContext
    created_at: datetime
    completed: bool = False

    def is_overdue(self, now: datetime) -> bool:
        return not self.completed and self.checkpoint.is_overdue(now)


@dataclass(frozen=True)
class ParsedTask:
    title: str
    checkpoint: Checkpoint


@dataclass(frozen=True)
class ParsedPlan:
    source_text: str
    tasks: tuple[ParsedTask, ...]
