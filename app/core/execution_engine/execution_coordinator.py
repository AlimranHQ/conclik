from typing import Any, Dict

from .execution_engine import ExecutionEngine
from .task_dispatcher import TaskDispatcher
from .worker_manager import WorkerManager
from .execution_scheduler import ExecutionScheduler


class ExecutionCoordinator:
    def __init__(
        self,
        engine: ExecutionEngine,
        dispatcher: TaskDispatcher,
        workers: WorkerManager,
        scheduler: ExecutionScheduler,
    ):
        self.engine = engine
        self.dispatcher = dispatcher
        self.workers = workers
        self.scheduler = scheduler

    def submit(
        self,
        task: Dict[str, Any],
    ) -> Dict[str, Any]:
        self.scheduler.schedule(task)

        next_task = self.scheduler.next_task()

        return self.dispatcher.dispatch(next_task)

    def status(self) -> Dict[str, Any]:
        return {
            "engine": self.engine.status(),
            "workers": self.workers.status(),
            "scheduler": self.scheduler.status(),
        }
