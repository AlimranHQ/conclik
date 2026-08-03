"""
Distributed Scheduler Runtime
Phase 10.20
"""

from app.core.distributed_scheduler.scheduler_queue import scheduler_queue
from app.core.distributed_scheduler.scheduler_registry import scheduler_registry


class SchedulerRuntime:

    async def schedule(self, task):

        scheduler_queue.push(task)

        return {
            "status": "scheduled",
            "queue_size": scheduler_queue.size(),
        }

    async def next(self):

        task = scheduler_queue.pop()

        if task is None:
            return {
                "status": "empty",
            }

        return {
            "status": "task_ready",
            "task": task,
            "available_nodes": scheduler_registry.count(),
        }


scheduler_runtime = SchedulerRuntime()
