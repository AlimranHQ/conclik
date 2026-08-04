from app.core.load_balancer.auto_rebalancer import AutoRebalancer


def test_auto_rebalancer():
    rebalancer = AutoRebalancer(threshold=10)

    workers = {
        "worker-1": 5,
        "worker-2": 12,
        "worker-3": 3,
    }

    assert rebalancer.needs_rebalance(workers) is True

    overloaded = rebalancer.overloaded_workers(workers)

    assert overloaded == ["worker-2"]

    status = rebalancer.status()

    assert status["component"] == "auto_rebalancer"
    assert status["threshold"] == 10

    print("PASS | Auto Rebalancer")


if __name__ == "__main__":
    test_auto_rebalancer()
