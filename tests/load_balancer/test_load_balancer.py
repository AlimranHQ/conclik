from app.core.load_balancer.load_balancer import LoadBalancer


def test_load_balancer():
    lb = LoadBalancer()

    lb.register("worker-1")
    lb.register("worker-2")
    lb.register("worker-3")

    assert lb.workers() == [
        "worker-1",
        "worker-2",
        "worker-3",
    ]

    assert lb.next_worker() == "worker-1"
    assert lb.next_worker() == "worker-2"
    assert lb.next_worker() == "worker-3"
    assert lb.next_worker() == "worker-1"

    status = lb.status()

    assert status["workers"] == 3
    assert status["strategy"] == "round_robin"

    print("PASS | Load Balancer")


if __name__ == "__main__":
    test_load_balancer()
