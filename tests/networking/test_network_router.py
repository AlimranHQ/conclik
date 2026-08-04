from app.core.networking.network_router import NetworkRouter


def test_network_router():
    router = NetworkRouter()

    router.add_route(
        "node_001",
        {
            "host": "192.168.1.10",
            "port": 9000
        }
    )

    router.add_route(
        "node_002",
        {
            "host": "192.168.1.11",
            "port": 9001
        }
    )

    assert router.has_route(
        "node_001"
    ) is True

    route = router.get_route(
        "node_001"
    )

    assert route["host"] == "192.168.1.10"
    assert route["port"] == 9000

    assert router.get_route(
        "unknown_node"
    ) is None

    router.remove_route(
        "node_002"
    )

    assert router.has_route(
        "node_002"
    ) is False

    status = router.status()

    assert status["routes"] == 1

    print("PASS | Network Router")


if __name__ == "__main__":
    test_network_router()
