from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from task_planner_agent_demo.domain.entities import Task
from task_planner_agent_demo.domain.repositories import TaskRepository
from task_planner_agent_demo.domain.value_objects import ChatContext, UserContext
from task_planner_agent_demo.infrastructure.mock_llm import MockPlanParser


@dataclass(frozen=True)
class ParsePlanResult:
    tasks: tuple[Task, ...]


class ParsePlanUseCase:
    def __init__(
        self,
        repository: TaskRepository,
        parser: MockPlanParser,
        now: datetime,
    ) -> None:
        self.repository = repository
        self.parser = parser
        self.now = now

    def execute(
        self,
        text: str,
        user: UserContext | None = None,
        chat: ChatContext | None = None,
    ) -> ParsePlanResult:
        user = user or UserContext(user_id="demo-user")
        chat = chat or ChatContext(chat_id="demo-chat")
        parsed = self.parser.parse(text)

        saved_tasks = []
        for parsed_task in parsed.tasks:
            saved_tasks.append(
                self.repository.save(
                    Task(
                        id=0,
                        title=parsed_task.title,
                        checkpoint=parsed_task.checkpoint,
                        user=user,
                        chat=chat,
                        created_at=self.now,
                    ),
                ),
            )

        return ParsePlanResult(tasks=tuple(saved_tasks))


class ListTasksUseCase:
    def __init__(self, repository: TaskRepository) -> None:
        self.repository = repository

    def execute(self) -> tuple[Task, ...]:
        return tuple(self.repository.list_all())


class CheckOverdueTasksUseCase:
    def __init__(self, repository: TaskRepository) -> None:
        self.repository = repository

    def execute(self, now: datetime) -> tuple[Task, ...]:
        return tuple(self.repository.find_overdue(now))
