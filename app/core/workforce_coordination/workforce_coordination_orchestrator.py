from app.core.workforce_coordination.workforce_coordination_engine import (
    WorkforceCoordinationEngine,
)
from app.core.workforce_coordination.workforce_task_router import (
    WorkforceTaskRouter,
)
from app.core.workforce_coordination.workforce_load_balancer import (
    WorkforceLoadBalancer,
)
from app.core.workforce_coordination.workforce_conflict_resolver import (
    WorkforceConflictResolver,
)
from app.core.workforce_coordination.workforce_coordination_decision_engine import (
    WorkforceCoordinationDecisionEngine,
)


class WorkforceCoordinationOrchestrator:

    async def run(self, task, workers, decisions):
        coordination_engine = WorkforceCoordinationEngine()
        task_router = WorkforceTaskRouter()
        load_balancer = WorkforceLoadBalancer()
        conflict_resolver = WorkforceConflictResolver()
        decision_engine = WorkforceCoordinationDecisionEngine()

        coordination_result = await coordination_engine.coordinate(
            {"workers": workers}
        )

        routing_result = await task_router.route(task, workers)

        load_result = await load_balancer.balance(workers)

        conflict_result = await conflict_resolver.resolve(decisions)

        decision_result = await decision_engine.decide(
            coordination_score=coordination_result["coordination"][
                "coordination_score"
            ],
            selected_worker=load_result["load_balance"]["selected_worker"],
            selected_load=load_result["load_balance"].get(
                "selected_load", 100
            ),
            conflict_detected=conflict_result["resolution"][
                "conflict_detected"
            ],
        )

        return {
            "status": "workforce_coordination_completed",
            "coordination": coordination_result,
            "routing": routing_result,
            "load_balance": load_result,
            "conflict": conflict_result,
            "decision": decision_result,
        }
