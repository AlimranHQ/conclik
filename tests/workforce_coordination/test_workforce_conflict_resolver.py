import asyncio

from app.core.workforce_coordination.workforce_conflict_resolver import (
    WorkforceConflictResolver,
)


async def run():
    resolver = WorkforceConflictResolver()

    decisions = [
        "execute_strategy_beta",
        "execute_strategy_gamma",
        "execute_strategy_beta",
    ]

    result = await resolver.resolve(decisions)

    print(result)

    resolution = result["resolution"]

    assert result["status"] == "workforce_conflict_resolved"
    assert resolution["conflict_detected"] is True
    assert resolution["decision_count"] == 3
    assert resolution["selected_decision"] == "execute_strategy_beta"
    assert resolution["mode"] == "majority_conflict_resolution"
    assert resolution["recommendation"] == "execute_resolved_decision"


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Conflict Resolver")
