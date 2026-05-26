from __future__ import annotations

import argparse
from datetime import datetime

from task_planner_agent_demo.application.presenters import (
    render_created_tasks,
    render_reminders,
    render_task_list,
)
from task_planner_agent_demo.application.use_cases import (
    CheckOverdueTasksUseCase,
    ListTasksUseCase,
    ParsePlanUseCase,
)
from task_planner_agent_demo.infrastructure.mock_llm import MockPlanParser
from task_planner_agent_demo.infrastructure.repositories import InMemoryTaskRepository


DEMO_NOW = datetime(2026, 5, 26, 16, 30)


def build_demo_cases() -> tuple[
    ParsePlanUseCase,
    ListTasksUseCase,
    CheckOverdueTasksUseCase,
]:
    repository = InMemoryTaskRepository()
    parser = MockPlanParser(today=DEMO_NOW)
    return (
        ParsePlanUseCase(repository, parser, now=DEMO_NOW),
        ListTasksUseCase(repository),
        CheckOverdueTasksUseCase(repository),
    )


def run_examples() -> None:
    parse_plan, list_tasks, check_overdue = build_demo_cases()
    examples = [
        "сегодня до 15:00 собрать 3D сцену, до 18:00 настроить камеру",
        "до 17:30 подготовить отчет, до 19:00 отправить клиенту резюме встречи",
    ]
    for index, example in enumerate(examples, start=1):
        print(f"## Example {index}: {example}")
        print(render_created_tasks(parse_plan.execute(example).tasks))
        print()
    print("## Current task list")
    print(render_task_list(list_tasks.execute()))
    print()
    print("## Reminder check")
    print(render_reminders(check_overdue.execute(DEMO_NOW)))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run the portfolio-safe task planner agent demo.",
    )
    parser.add_argument("command", nargs="?", choices=["parse", "reminders", "list"])
    parser.add_argument("message", nargs="*")
    parser.add_argument("--examples", action="store_true")
    args = parser.parse_args()

    if args.examples:
        run_examples()
        return

    parse_plan, list_tasks, check_overdue = build_demo_cases()
    if args.command == "parse":
        if not args.message:
            parser.error("parse requires a plan message")
        result = parse_plan.execute(" ".join(args.message))
        print(render_created_tasks(result.tasks))
    elif args.command == "list":
        print(render_task_list(list_tasks.execute()))
    elif args.command == "reminders":
        parse_plan.execute("до 15:00 собрать 3D сцену, до 18:00 настроить камеру")
        print(render_reminders(check_overdue.execute(DEMO_NOW)))
    else:
        parser.error("provide a command or use --examples")


if __name__ == "__main__":
    main()
