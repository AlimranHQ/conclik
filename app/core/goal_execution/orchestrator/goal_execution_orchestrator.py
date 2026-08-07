from app.core.goal_execution.registry.goal_registry import GoalRegistry
from app.core.goal_execution.planning.goal_decomposition_engine import GoalDecompositionEngine
from app.core.goal_execution.monitoring.task_execution_monitor import TaskExecutionMonitor


class GoalExecutionOrchestrator:

    def __init__(self):
        self.registry = GoalRegistry()
        self.planner = GoalDecompositionEngine()
        self.monitor = TaskExecutionMonitor()


    def run(self):

        goal = self.registry.register(
            "EnterpriseAutonomousExecution",
            "agi_goal"
        )

        plan = self.planner.decompose(
            "EnterpriseAutonomousExecution",
            [
                "Analyze Goal",
                "Create Strategy",
                "Generate Tasks",
                "Execute Tasks",
                "Evaluate Result"
            ]
        )

        execution = self.monitor.update(
            "Analyze Goal",
            "completed"
        )

        return {
            "status": "goal_execution_ready",
            "goal": goal,
            "plan": plan,
            "execution": execution
        }
