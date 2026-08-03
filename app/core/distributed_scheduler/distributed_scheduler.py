"""
Distributed Scheduler
Phase 10.20
"""

from app.core.distributed_scheduler.scheduler_runtime import scheduler_runtime
from app.core.distributed_scheduler.scheduler_executor import scheduler_executor
from app.core.distributed_scheduler.scheduler_registry import scheduler_registry


class DistributedScheduler:

    async def run(self, task):

        await scheduler_runtime.schedule(task)

        result = await scheduler_executor.execute()

        return {
            "status": "distributed_scheduler_ready",
            "task": task,
            "result": result,
            "registered_nodes": scheduler_registry.count(),
        }


distributed_scheduler = DistributedScheduler()
