from __future__ import annotations

import re
from datetime import datetime

from task_planner_agent_demo.domain.entities import ParsedPlan, ParsedTask
from task_planner_agent_demo.domain.value_objects import Checkpoint


class MockPlanParser:
    """Deterministic stand-in for an LLM plan parser."""

    DEADLINE_RE = re.compile(
        r"(?:до|к)\s*(?P<hour>\d{1,2})(?::(?P<minute>\d{2}))?\s+(?P<title>[^,;.]+)",
        re.IGNORECASE,
    )

    def __init__(self, today: datetime) -> None:
        self.today = today

    def parse(self, text: str) -> ParsedPlan:
        tasks: list[ParsedTask] = []
        for match in self.DEADLINE_RE.finditer(text):
            hour = int(match.group("hour"))
            minute = int(match.group("minute") or 0)
            title = self._normalize_title(match.group("title"))
            checkpoint = self.today.replace(hour=hour, minute=minute, second=0, microsecond=0)
            tasks.append(ParsedTask(title=title, checkpoint=Checkpoint(checkpoint)))

        if tasks:
            return ParsedPlan(source_text=text, tasks=tuple(tasks))

        fallback_checkpoint = self.today.replace(hour=18, minute=0, second=0, microsecond=0)
        return ParsedPlan(
            source_text=text,
            tasks=(ParsedTask(title=text.strip(), checkpoint=Checkpoint(fallback_checkpoint)),),
        )

    @staticmethod
    def _normalize_title(value: str) -> str:
        value = value.strip(" ,.;")
        prefixes = ("и ", "потом ", "затем ")
        lowered = value.casefold()
        for prefix in prefixes:
            if lowered.startswith(prefix):
                return value[len(prefix) :].strip()
        return value
