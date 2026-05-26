from __future__ import annotations

from datetime import datetime

from task_planner_agent_demo.domain.entities import Task
from task_planner_agent_demo.domain.repositories import TaskRepository


class InMemoryTaskRepository(TaskRepository):
    def __init__(self) -> None:
        self._tasks: list[Task] = []
        self._next_id = 1

    def save(self, task: Task) -> Task:
        saved = Task(
            id=self._next_id,
            title=task.title,
            checkpoint=task.checkpoint,
            user=task.user,
            chat=task.chat,
            created_at=task.created_at,
            completed=task.completed,
        )
        self._next_id += 1
        self._tasks.append(saved)
        return saved

    def list_all(self) -> list[Task]:
        return list(self._tasks)

    def find_overdue(self, now: datetime) -> list[Task]:
        return [task for task in self._tasks if task.is_overdue(now)]
