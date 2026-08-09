from app.core.workforce_performance.workforce_performance_engine import (
    WorkforcePerformanceEngine,
)
from app.core.workforce_performance.worker_performance_analyzer import (
    WorkerPerformanceAnalyzer,
)
from app.core.workforce_performance.worker_reliability_scorer import (
    WorkerReliabilityScorer,
)
from app.core.workforce_performance.worker_reassignment_engine import (
    WorkerReassignmentEngine,
)
from app.core.workforce_performance.workforce_performance_decision_engine import (
    WorkforcePerformanceDecisionEngine,
)


class WorkforcePerformanceOrchestrator:

    async def run(self, workers):
        performance_engine = WorkforcePerformanceEngine()
        analyzer = WorkerPerformanceAnalyzer()
        reliability_scorer = WorkerReliabilityScorer()
        reassignment_engine = WorkerReassignmentEngine()
        decision_engine = WorkforcePerformanceDecisionEngine()

        performance_result = await performance_engine.assess(workers)
        performance = performance_result["performance"]

        analysis_result = await analyzer.analyze(workers)
        analysis = analysis_result["analysis"]

        reliability_result = await reliability_scorer.score(
            [
                {
                    **worker,
                    "reliability_score": round(
                        (
                            worker.get("performance_score", 0)
                            + worker.get("success_rate", 0)
                            + worker.get("consistency_score", 0)
                        ) / 3,
                        2,
                    ),
                }
                for worker in workers
            ]
        )
        reliability = reliability_result["reliability"]

        reassignment_workers = [
            {
                **worker,
                "reliability_score": next(
                    (
                        item["reliability_score"]
                        for item in reliability["workers"]
                        if item["name"] == worker["name"]
                    ),
                    0,
                ),
            }
            for worker in workers
        ]

        reassignment_result = await reassignment_engine.evaluate(
            reassignment_workers
        )
        reassignment = reassignment_result["reassignment"]

        decision_result = await decision_engine.decide(
            performance,
            analysis,
            reliability,
            reassignment,
        )

        return {
            "status": "workforce_performance_completed",
            "performance": performance_result,
            "analysis": analysis_result,
            "reliability": reliability_result,
            "reassignment": reassignment_result,
            "decision": decision_result,
        }
