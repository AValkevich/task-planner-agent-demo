from __future__ import annotations

from task_planner_agent_demo.domain.entities import Task


def render_created_tasks(tasks: tuple[Task, ...]) -> str:
    lines = [f"Создано задач: {len(tasks)}"]
    for task in tasks:
        lines.append(f"- {task.title} — deadline {task.checkpoint.render()}")
    return "\n".join(lines)


def render_task_list(tasks: tuple[Task, ...]) -> str:
    if not tasks:
        return "Задач нет"
    return "\n".join(
        f"{task.id}. {task.title} — {task.checkpoint.render()}"
        for task in tasks
    )


def render_reminders(tasks: tuple[Task, ...]) -> str:
    if not tasks:
        return "Просроченных задач нет"
    lines = ["Просроченные задачи:"]
    for task in tasks:
        lines.append(f"- {task.title} — было до {task.checkpoint.render()}")
    return "\n".join(lines)
