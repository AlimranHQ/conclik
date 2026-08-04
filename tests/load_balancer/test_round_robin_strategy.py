from app.core.load_balancer.round_robin_strategy import RoundRobinStrategy


def test_round_robin_strategy():
    strategy = RoundRobinStrategy()

    workers = [
        "worker-1",
        "worker-2",
        "worker-3",
    ]

    assert strategy.select(workers) == "worker-1"
    assert strategy.select(workers) == "worker-2"
    assert strategy.select(workers) == "worker-3"
    assert strategy.select(workers) == "worker-1"

    status = strategy.status()

    assert status["strategy"] == "round_robin"

    print("PASS | Round Robin Strategy")


if __name__ == "__main__":
    test_round_robin_strategy()
