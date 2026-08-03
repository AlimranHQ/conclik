"""
Distributed Scheduler Executor
Phase 10.20
"""

from app.core.distributed_scheduler.scheduler_runtime import scheduler_runtime
from app.core.distributed_scheduler.scheduler_registry import scheduler_registry


class SchedulerExecutor:

    async def execute(self):

        task_info = await scheduler_runtime.next()

        if task_info["status"] != "task_ready":
            return task_info

        nodes = scheduler_registry.all()

        if not nodes:
            return {
                "status": "no_nodes",
                "task": task_info["task"],
            }

        selected = list(nodes.keys())[0]

        return {
            "status": "execution_ready",
            "task": task_info["task"],
            "node": selected,
            "total_nodes": scheduler_registry.count(),
        }


scheduler_executor = SchedulerExecutor()
