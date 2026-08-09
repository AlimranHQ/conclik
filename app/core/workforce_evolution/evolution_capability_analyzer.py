class EvolutionCapabilityAnalyzer:

    async def analyze(self, capabilities):
        learning = capabilities.get("learning_score", 0)
        performance = capabilities.get("performance_score", 0)
        reliability = capabilities.get("reliability_score", 0)
        coordination = capabilities.get("coordination_score", 0)
        optimization = capabilities.get("optimization_score", 0)

        capability_scores = {
            "learning": learning,
            "performance": performance,
            "reliability": reliability,
            "coordination": coordination,
            "optimization": optimization,
        }

        strongest_capability = max(
            capability_scores,
            key=capability_scores.get,
        )

        weakest_capability = min(
            capability_scores,
            key=capability_scores.get,
        )

        capability_gap = round(
            capability_scores[strongest_capability]
            - capability_scores[weakest_capability],
            2,
        )

        if capability_gap <= 5:
            priority = "low"
            recommendation = "maintain_balanced_capabilities"
        elif capability_gap <= 10:
            priority = "medium"
            recommendation = "strengthen_weak_capability"
        else:
            priority = "high"
            recommendation = "rebalance_workforce_capabilities"

        capability_score = round(
            sum(capability_scores.values()) / len(capability_scores),
            2,
        )

        return {
            "status": "evolution_capabilities_analyzed",
            "analysis": {
                "capability_score": capability_score,
                "capability_scores": capability_scores,
                "strongest_capability": strongest_capability,
                "weakest_capability": weakest_capability,
                "capability_gap": capability_gap,
                "priority": priority,
                "recommendation": recommendation,
            },
        }
