from app.core.load_balancer.priority_strategy import PriorityStrategy


def test_priority_strategy():
    strategy = PriorityStrategy()

    workers = {
        "worker-1": 5,
        "worker-2": 10,
        "worker-3": 7,
    }

    selected = strategy.select(workers)

    assert selected == "worker-2"

    status = strategy.status()

    assert status["strategy"] == "priority"

    print("PASS | Priority Strategy")


if __name__ == "__main__":
    test_priority_strategy()
