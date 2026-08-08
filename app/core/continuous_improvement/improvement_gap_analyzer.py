class ImprovementGapAnalyzer:

    async def analyze(self, context=None):

        context = context or {}

        signals = {
            "feedback": context.get("feedback_score", 94.89),
            "learning": context.get("learning_score", 95.67),
            "optimization": context.get("optimization_score", 95.32),
            "execution": context.get("execution_score", 93.78),
            "strategy": context.get("strategy_score", 95.45),
        }

        target = 96.0

        gaps = {
            name: round(max(target - score, 0), 2)
            for name, score in signals.items()
        }

        largest_gap_area = max(gaps, key=gaps.get)
        average_gap = round(sum(gaps.values()) / len(gaps), 2)

        if average_gap <= 1.0:
            priority = "low"
            recommendation = "maintain_continuous_improvement"
        elif average_gap <= 3.0:
            priority = "medium"
            recommendation = "optimize_priority_gaps"
        else:
            priority = "high"
            recommendation = "target_major_improvement_gaps"

        return {
            "status": "improvement_gaps_analyzed",
            "analysis": {
                "target_score": target,
                "average_gap": average_gap,
                "largest_gap_area": largest_gap_area,
                "largest_gap": gaps[largest_gap_area],
                "priority": priority,
                "recommendation": recommendation,
                "gaps": gaps,
            },
        }
