class MetaReasoningEngine:

    async def analyze(self, context):

        reasoning = context.get("reasoning", {})
        reflection = context.get("reflection", {})
        optimization = context.get("optimization", {})

        reasoning_score = reasoning.get("score", 0)
        reflection_score = reflection.get("score", 0)
        optimization_score = optimization.get("score", 0)

        meta_score = round(
            (
                reasoning_score
                + reflection_score
                + optimization_score
            ) / 3,
            2,
        )

        if meta_score >= 90:
            quality = "excellent"
            recommendation = "retain_reasoning_strategy"

        elif meta_score >= 75:
            quality = "good"
            recommendation = "refine_reasoning_strategy"

        elif meta_score >= 50:
            quality = "moderate"
            recommendation = "reassess_reasoning_strategy"

        else:
            quality = "weak"
            recommendation = "rebuild_reasoning_strategy"

        return {
            "status": "meta_reasoning_analyzed",
            "meta_reasoning": {
                "score": meta_score,
                "quality": quality,
                "recommendation": recommendation,
                "sources": {
                    "reasoning": reasoning_score,
                    "reflection": reflection_score,
                    "optimization": optimization_score,
                },
            },
        }
