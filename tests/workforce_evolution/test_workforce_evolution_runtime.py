import asyncio

from app.core.workforce_evolution.workforce_evolution_runtime import (
    WorkforceEvolutionRuntime,
)


def test_workforce_evolution_runtime():
    runtime = WorkforceEvolutionRuntime()

    result = asyncio.run(
        runtime.run(
            {
                "learning": {"score": 96},
                "performance": {"score": 95},
                "coordination": {"score": 94},
                "autonomy": {"score": 97},
                "optimization": {"score": 96},
            }
        )
    )

    print(result)

    assert result["status"] == "workforce_evolution_runtime_ready"

    runtime_result = result["runtime"]

    assert runtime_result["score"] >= 90
    assert runtime_result["state"] == "evolution_ready"
    assert runtime_result["next_action"] == "advance_workforce_capability"
    assert runtime_result["evolution_ready"] is True


if __name__ == "__main__":
    test_workforce_evolution_runtime()
    print("PASS | Workforce Evolution Runtime")
