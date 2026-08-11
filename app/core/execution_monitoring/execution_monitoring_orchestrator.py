from app.core.execution_monitoring.execution_monitoring_engine import (
    ExecutionMonitoringEngine,
)
from app.core.execution_monitoring.execution_performance_analyzer import (
    ExecutionPerformanceAnalyzer,
)
from app.core.execution_monitoring.execution_deviation_detector import (
    ExecutionDeviationDetector,
)
from app.core.execution_monitoring.execution_health_evaluator import (
    ExecutionHealthEvaluator,
)
from app.core.execution_monitoring.execution_monitoring_decision_engine import (
    ExecutionMonitoringDecisionEngine,
)


class ExecutionMonitoringOrchestrator:

    async def run(self, context):
        monitoring_result = await ExecutionMonitoringEngine().monitor(context)

        performance_result = await ExecutionPerformanceAnalyzer().analyze(
            context
        )

        deviation_result = await ExecutionDeviationDetector().detect(context)

        health_context = {
            "monitoring": monitoring_result["monitoring"],
            "performance": {
                "score": performance_result["analysis"]["performance_score"],
            },
            "deviation": deviation_result["deviation"],
        }

        health_result = await ExecutionHealthEvaluator().evaluate(
            health_context
        )

        decision_context = {
            "monitoring": monitoring_result["monitoring"],
            "performance": {
                "score": performance_result["analysis"]["performance_score"],
            },
            "deviation": deviation_result["deviation"],
            "health": health_result["health"],
        }

        decision_result = await ExecutionMonitoringDecisionEngine().decide(
            decision_context
        )

        return {
            "status": "execution_monitoring_completed",
            "monitoring": monitoring_result,
            "performance": performance_result,
            "deviation": deviation_result,
            "health": health_result,
            "decision": decision_result,
        }
