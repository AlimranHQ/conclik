"""
Distributed Orchestrator Context
Phase 10.19
"""


class DistributedContext:

    def __init__(self):
        self.context = {}

    def update(self, key, value):
        self.context[key] = value

    def get(self):
        return self.context


distributed_context = DistributedContext()
