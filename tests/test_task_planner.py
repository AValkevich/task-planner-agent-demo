from __future__ import annotations

import unittest

from task_planner_agent_demo.cli import DEMO_NOW, build_demo_cases


class TaskPlannerDemoTest(unittest.TestCase):
    def setUp(self) -> None:
        self.parse_plan, self.list_tasks, self.check_overdue = build_demo_cases()

    def test_parses_multiple_tasks_with_separate_checkpoints(self) -> None:
        result = self.parse_plan.execute(
            "сегодня до 15:00 собрать 3D сцену, до 18:00 настроить камеру",
        )

        self.assertEqual(len(result.tasks), 2)
        self.assertEqual(result.tasks[0].title, "собрать 3D сцену")
        self.assertEqual(result.tasks[0].checkpoint.value.hour, 15)
        self.assertEqual(result.tasks[1].title, "настроить камеру")
        self.assertEqual(result.tasks[1].checkpoint.value.hour, 18)

    def test_lists_saved_tasks(self) -> None:
        self.parse_plan.execute("до 17:00 подготовить отчет")

        tasks = self.list_tasks.execute()

        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "подготовить отчет")

    def test_finds_overdue_tasks(self) -> None:
        self.parse_plan.execute("до 15:00 собрать 3D сцену, до 18:00 настроить камеру")

        overdue = self.check_overdue.execute(DEMO_NOW)

        self.assertEqual(len(overdue), 1)
        self.assertEqual(overdue[0].title, "собрать 3D сцену")


if __name__ == "__main__":
    unittest.main()
