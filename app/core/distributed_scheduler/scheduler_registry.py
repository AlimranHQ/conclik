"""
Distributed Scheduler Registry
Phase 10.20
"""

class SchedulerRegistry:

    def __init__(self):
        self._nodes = {}

    def register(self, name: str, node):
        self._nodes[name] = node

    def unregister(self, name: str):
        self._nodes.pop(name, None)

    def get(self, name: str):
        return self._nodes.get(name)

    def all(self):
        return self._nodes

    def count(self):
        return len(self._nodes)


scheduler_registry = SchedulerRegistry()
