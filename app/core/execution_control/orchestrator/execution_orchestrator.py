from app.core.execution_control.registry.execution_registry import ExecutionRegistry
from app.core.execution_control.queue.execution_queue_engine import ExecutionQueueEngine
from app.core.execution_control.monitoring.execution_state_monitor import ExecutionStateMonitor


class ExecutionOrchestrator:

    def __init__(self):

        self.registry = ExecutionRegistry()
        self.queue = ExecutionQueueEngine()
        self.monitor = ExecutionStateMonitor()


    def run(self):

        execution = self.registry.register(
            "EnterpriseWorkflowExecution",
            "workflow"
        )

        queued = self.queue.enqueue(
            "EnterpriseWorkflowExecution",
            "high"
        )

        state = self.monitor.update(
            "EnterpriseWorkflowExecution",
            "completed"
        )

        return {
            "status": "execution_control_ready",
            "registry": execution,
            "queue": queued,
            "state": state
        }
