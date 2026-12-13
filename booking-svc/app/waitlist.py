"""Waitlist for full classes: first come, first served."""

from collections import deque
from dataclasses import dataclass, field


@dataclass
class Waitlist:
    """Users waiting for a spot in one class."""

    capacity: int
    _queue: deque = field(default_factory=deque)

    def __post_init__(self) -> None:
        if self.capacity < 1:
            raise ValueError("capacity must be at least 1")

    def join(self, user_id: int) -> int:
        """Adds the user and returns their position (1 = next). Joining twice keeps the place."""
        if user_id in self._queue:
            return self.position(user_id)
        if len(self._queue) >= self.capacity:
            raise OverflowError("the waitlist is full")
        self._queue.append(user_id)
        return len(self._queue)

    def leave(self, user_id: int) -> bool:
        """Removes the user; False if they were not waiting."""
        if user_id not in self._queue:
            return False
        self._queue.remove(user_id)
        return True

    def position(self, user_id: int) -> int:
        """1-based position, or 0 if the user is not waiting."""
        return list(self._queue).index(user_id) + 1 if user_id in self._queue else 0

    def promote(self) -> int | None:
        """A spot opened: returns the next user, or None if nobody is waiting."""
        return self._queue.popleft() if self._queue else None

    def __len__(self) -> int:
        return len(self._queue)
