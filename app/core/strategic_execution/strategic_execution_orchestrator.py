from app.core.strategic_execution.strategic_execution_engine import (
    StrategicExecutionEngine,
)
from app.core.strategic_execution.resource_allocation_engine import (
    ResourceAllocationEngine,
)
from app.core.strategic_execution.execution_readiness_validator import (
    ExecutionReadinessValidator,
)
from app.core.strategic_execution.strategic_execution_decision_engine import (
    StrategicExecutionDecisionEngine,
)


class StrategicExecutionOrchestrator:

    async def run(
        self,
        priority,
        strategy,
        risk,
        resources,
    ):
        execution_engine = StrategicExecutionEngine()
        allocation_engine = ResourceAllocationEngine()
        validator = ExecutionReadinessValidator()
        decision_engine = StrategicExecutionDecisionEngine()

        execution = await execution_engine.assess(
            priority,
            strategy,
        )

        allocation = await allocation_engine.allocate(
            execution["execution"],
            resources,
        )

        validation = await validator.validate(
            execution["execution"],
            allocation["allocation"],
        )

        decision = await decision_engine.decide(
            validation["validation"],
            strategy,
            risk,
        )

        return {
            "status": "strategic_execution_completed",
            "execution": execution,
            "allocation": allocation,
            "validation": validation,
            "decision": decision,
        }
