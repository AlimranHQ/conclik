import asyncio

from app.core.workforce_performance.worker_reliability_scorer import (
    WorkerReliabilityScorer,
)


async def run():
    scorer = WorkerReliabilityScorer()

    workers = [
        {
            "name": "worker_alpha",
            "performance_score": 94.0,
            "success_rate": 96.0,
            "consistency_score": 95.0,
        },
        {
            "name": "worker_beta",
            "performance_score": 98.0,
            "success_rate": 97.0,
            "consistency_score": 99.0,
        },
        {
            "name": "worker_gamma",
            "performance_score": 92.0,
            "success_rate": 93.0,
            "consistency_score": 94.0,
        },
    ]

    result = await scorer.score(workers)

    print(result)

    reliability = result["reliability"]

    assert result["status"] == "worker_reliability_scored"
    assert reliability["worker_count"] == 3
    assert reliability["average_reliability"] == 95.33
    assert reliability["workers"][0]["reliability_score"] == 95.0
    assert reliability["workers"][1]["reliability_score"] == 98.0
    assert reliability["workers"][2]["reliability_score"] == 93.0
    assert reliability["mode"] == "workforce_reliability_monitoring"
    assert (
        reliability["recommendation"]
        == "maintain_reliable_workforce"
    )


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Worker Reliability Scorer")
