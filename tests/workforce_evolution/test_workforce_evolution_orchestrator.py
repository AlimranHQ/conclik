import asyncio

from app.core.workforce_evolution.workforce_evolution_orchestrator import (
    WorkforceEvolutionOrchestrator,
)


def test_workforce_evolution_orchestrator():
    orchestrator = WorkforceEvolutionOrchestrator()

    result = asyncio.run(
        orchestrator.orchestrate(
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

    assert result["status"] == "orchestration_completed"
    assert result["orchestration"]["score"] >= 90
    assert result["orchestration"]["decision"] == "evolve"
    assert result["orchestration"]["evolution_ready"] is True


if __name__ == "__main__":
    test_workforce_evolution_orchestrator()
    print("PASS | Workforce Evolution Orchestrator")
