"""
Distributed Orchestrator Registry
Phase 10.19
"""


class DistributedRegistry:

    def __init__(self):
        self._nodes = [
            "master_runtime",
            "brain_runtime",
            "execution_runtime",
        ]

    def register(self, node: str):
        if node not in self._nodes:
            self._nodes.append(node)

    def nodes(self):
        return list(self._nodes)


distributed_registry = DistributedRegistry()
