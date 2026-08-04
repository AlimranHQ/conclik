from app.core.load_balancer.least_loaded_strategy import LeastLoadedStrategy


def test_least_loaded_strategy():
    strategy = LeastLoadedStrategy()

    workers = {
        "worker-1": 5,
        "worker-2": 2,
        "worker-3": 8,
    }

    selected = strategy.select(workers)

    assert selected == "worker-2"

    status = strategy.status()

    assert status["strategy"] == "least_loaded"

    print("PASS | Least Loaded Strategy")


if __name__ == "__main__":
    test_least_loaded_strategy()
