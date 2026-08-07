from app.core.autonomous_execution.controller.autonomous_execution_controller import AutonomousExecutionController
from app.core.autonomous_execution.supervisor.execution_supervisor import ExecutionSupervisor


class SelfMonitoringExecutionPipeline:

    def __init__(self):
        self.controller = AutonomousExecutionController()
        self.supervisor = ExecutionSupervisor()

    def run(self):

        execution_result = self.controller.execute()

        supervision = self.supervisor.supervise(
            execution_result["execution"]
        )

        return {
            "status": "self_monitoring_execution_ready",
            "execution": execution_result,
            "supervision": supervision
        }
