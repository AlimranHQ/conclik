import asyncio

from app.core.workforce_evolution.evolution_capability_analyzer import (
    EvolutionCapabilityAnalyzer,
)


async def run():
    analyzer = EvolutionCapabilityAnalyzer()

    capabilities = {
        "learning_score": 96.14,
        "performance_score": 95.33,
        "reliability_score": 95.33,
        "coordination_score": 95.67,
        "optimization_score": 98.22,
    }

    result = await analyzer.analyze(capabilities)

    print(result)

    analysis = result["analysis"]

    assert result["status"] == "evolution_capabilities_analyzed"
    assert analysis["capability_score"] == 96.14
    assert analysis["strongest_capability"] == "optimization"
    assert analysis["weakest_capability"] == "performance"
    assert analysis["capability_gap"] == 2.89
    assert analysis["priority"] == "low"
    assert analysis["recommendation"] == "maintain_balanced_capabilities"


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Evolution Capability Analyzer")
