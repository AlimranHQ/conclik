"""
Phase 10.19
Distributed Runtime
"""

from app.core.distributed_orchestrator.distributed_registry import distributed_registry
from app.core.distributed_orchestrator.distributed_executor import distributed_executor


class DistributedRuntime:

    async def run(self, goal):

        nodes = distributed_registry.nodes()

        result = await distributed_executor.execute(
            goal=goal,
            nodes=nodes,
        )

        return {
            "status": "distributed_runtime_ready",
            "goal": goal,
            "nodes": nodes,
            "execution": result,
        }


distributed_runtime = DistributedRuntime()
