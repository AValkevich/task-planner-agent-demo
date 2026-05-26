# Task Planner Agent Demo

Portfolio-safe demo of an AI-assisted task planning bot.

This repository is a sanitized portfolio fork of a real production project. It
keeps the architectural idea and core workflow, but replaces all real chat
data, bot tokens, database credentials, deployment details, and external LLM
calls with deterministic mocks and local demo data.

## What it demonstrates

- parsing natural-language work plans into structured tasks;
- separate checkpoints/deadlines per task;
- clean architecture boundaries: domain, application use cases, infrastructure;
- repository abstraction with an in-memory implementation for the demo;
- reminder selection for overdue tasks;
- deterministic tests without Telegram, PostgreSQL, or real LLM calls.

## What is intentionally mocked

- No Telegram bot token or webhook.
- No OpenRouter or external LLM API.
- No PostgreSQL credentials or production database.
- No real user IDs, chat IDs, plans, or team data.

## Quick start

```bash
python3 -m task_planner_agent_demo.cli --examples
python3 -m task_planner_agent_demo.cli parse "сегодня до 15:00 собрать 3D сцену, до 18:00 настроить камеру"
python3 -m task_planner_agent_demo.cli reminders
```

Run tests:

```bash
python3 -m unittest discover -s tests
```

## Architecture

```text
task_planner_agent_demo/
  domain/
    entities.py        Task and ParsedPlan
    value_objects.py   Checkpoint and contexts
    repositories.py    Repository contracts

  application/
    use_cases.py       ParsePlan, ListTasks, CheckOverdue
    presenters.py      Human-readable output formatting

  infrastructure/
    mock_llm.py        deterministic plan parser
    repositories.py    in-memory task repository

  cli.py               demo entrypoint
```

## Example

Input:

```text
сегодня до 15:00 собрать 3D сцену, до 18:00 настроить камеру
```

Output:

```text
Создано задач: 2
- собрать 3D сцену — deadline 2026-05-26 15:00
- настроить камеру — deadline 2026-05-26 18:00
```

## Design notes

The demo intentionally separates:

1. language parsing;
2. business rules for task/checkpoint entities;
3. persistence through a repository contract;
4. presentation formatting.

That makes the workflow testable and allows the real system to swap Telegram,
PostgreSQL, or an LLM provider without changing the domain rules.
