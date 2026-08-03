"""
Distributed Scheduler Queue
Phase 10.20
"""

from collections import deque


class SchedulerQueue:

    def __init__(self):
        self._queue = deque()

    def push(self, task):
        self._queue.append(task)

    def pop(self):
        if self._queue:
            return self._queue.popleft()
        return None

    def peek(self):
        if self._queue:
            return self._queue[0]
        return None

    def clear(self):
        self._queue.clear()

    def size(self):
        return len(self._queue)

    def empty(self):
        return len(self._queue) == 0


scheduler_queue = SchedulerQueue()
