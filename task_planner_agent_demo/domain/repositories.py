from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime

from task_planner_agent_demo.domain.entities import Task


class TaskRepository(ABC):
    @abstractmethod
    def save(self, task: Task) -> Task:
        raise NotImplementedError

    @abstractmethod
    def list_all(self) -> list[Task]:
        raise NotImplementedError

    @abstractmethod
    def find_overdue(self, now: datetime) -> list[Task]:
        raise NotImplementedError
