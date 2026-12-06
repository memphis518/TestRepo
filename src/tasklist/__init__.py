"""A small task list that keeps its tasks in memory."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Task:
    title: str
    done: bool = False
    priority: int = 2

    def __str__(self) -> str:
        return self.title


class TaskList:
    def __init__(self) -> None:
        self._tasks: list[Task] = []

    def add(self, title: str, priority: int = 2) -> Task:
        if not 1 <= priority <= 3:
            raise ValueError(f"priority must be between 1 and 3, got {priority}")
        task = Task(title, priority=priority)
        self._tasks.append(task)
        return task

    def complete(self, title: str) -> None:
        wanted = title.casefold()
        for task in self._tasks:
            if task.title.casefold() == wanted:
                task.done = True
                return
        raise KeyError(title)

    def remove(self, title: str) -> None:
        wanted = title.casefold()
        for index, task in enumerate(self._tasks):
            if task.title.casefold() == wanted:
                del self._tasks[index]
                return
        raise KeyError(title)

    def pending(self) -> list[Task]:
        # sorted() is stable, so equal priorities keep their insertion order.
        return sorted((t for t in self._tasks if not t.done), key=lambda t: t.priority)

    def clear(self) -> None:
        self._tasks.clear()
