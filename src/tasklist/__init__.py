"""A tiny task list, used as the factory's fixture repository."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Task:
    title: str
    done: bool = False


class TaskList:
    def __init__(self) -> None:
        self._tasks: list[Task] = []

    def add(self, title: str) -> Task:
        task = Task(title)
        self._tasks.append(task)
        return task

    def complete(self, title: str) -> None:
        for task in self._tasks:
            if task.title == title:
                task.done = True
                return
        raise KeyError(title)

    def pending(self) -> list[Task]:
        return [t for t in self._tasks if not t.done]
