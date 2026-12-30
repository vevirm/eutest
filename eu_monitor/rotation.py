from __future__ import annotations

import math
import time
from typing import Any, Callable, Iterable, TypeVar


T = TypeVar("T")


class DeadlineExceeded(RuntimeError):
    """The internal collection budget expired; partial output must be saved."""


class RunDeadline:
    """A monotonic, injectable deadline for deterministic tests."""

    def __init__(self, budget_minutes: int | float, *, clock: Callable[[], float] | None = None):
        self.clock = clock if clock is not None else time.monotonic
        self.started = self.clock()
        self.budget_seconds = max(0.0, float(budget_minutes) * 60.0)

    @property
    def enabled(self) -> bool:
        return self.budget_seconds > 0

    def elapsed_seconds(self) -> float:
        return max(0.0, self.clock() - self.started)

    def remaining_seconds(self) -> float:
        if not self.enabled:
            return math.inf
        return max(0.0, self.budget_seconds - self.elapsed_seconds())

    def expired(self) -> bool:
        return self.enabled and self.remaining_seconds() <= 0

    def check(self) -> None:
        if self.expired():
            raise DeadlineExceeded("Internal collection budget exhausted")

    def timeout_seconds(self, configured_seconds: int) -> int:
        """Cap a network timeout by the remaining budget, with a one-second floor."""
        remaining = self.remaining_seconds()
        if not math.isfinite(remaining):
            return configured_seconds
        return max(1, min(int(configured_seconds), int(math.ceil(remaining))))


def topic_name(query: dict[str, Any]) -> str:
    value = query.get("topic")
    return str(value).strip() if value is not None and str(value).strip() else "Uncategorized"


def item_identifier(item: Any, id_key: str | Callable[[Any], str]) -> str:
    if callable(id_key):
        return str(id_key(item))
    if isinstance(item, dict):
        return str(item[id_key])
    return str(item)


def rotate_items(
    items: Iterable[T],
    cursor_id: str | None,
    *,
    id_key: str | Callable[[Any], str] = "id",
) -> list[T]:
    """Return a deterministic circular order beginning at the persisted ID cursor."""
    ordered = list(items)
    if not ordered:
        return []
    identifiers = [item_identifier(item, id_key) for item in ordered]
    start = identifiers.index(cursor_id) if cursor_id in identifiers else 0
    return ordered[start:] + ordered[:start]


def select_rotation(
    items: Iterable[T],
    cursor_id: str | None,
    *,
    id_key: str | Callable[[Any], str] = "id",
    limit: int | None = None,
) -> list[T]:
    """Select a rotating order; the default has no arbitrary batch-size cap."""
    ordered = rotate_items(items, cursor_id, id_key=id_key)
    if limit is None:
        return ordered
    if type(limit) is not int or limit < 1:
        raise ValueError("Rotation limit must be a positive integer or None")
    return ordered[:limit]


def provisional_cursor(ordered: Iterable[T], *, id_key: str | Callable[[Any], str] = "id") -> str | None:
    """Advance one place before collection so a hard stop cannot pin the same batch."""
    items = list(ordered)
    if not items:
        return None
    return item_identifier(items[1 % len(items)], id_key)


def cursor_after_attempts(
    ordered: Iterable[T],
    attempted_ids: Iterable[str],
    *,
    id_key: str | Callable[[Any], str] = "id",
) -> str | None:
    """Resume at the first unattempted item, or rotate the order after a full scan."""
    items = list(ordered)
    if not items:
        return None
    attempted = set(attempted_ids)
    if not attempted:
        return provisional_cursor(items, id_key=id_key)
    for item in items:
        identifier = item_identifier(item, id_key)
        if identifier not in attempted:
            return identifier
    return provisional_cursor(items, id_key=id_key)


def interleave_tasks(primary: list[T], secondary: list[T], *, secondary_first: bool = False) -> list[T]:
    """Interleave two task lists so one collector channel cannot starve the other."""
    first, second = (secondary, primary) if secondary_first else (primary, secondary)
    mixed: list[T] = []
    for index in range(max(len(first), len(second))):
        if index < len(first):
            mixed.append(first[index])
        if index < len(second):
            mixed.append(second[index])
    return mixed
