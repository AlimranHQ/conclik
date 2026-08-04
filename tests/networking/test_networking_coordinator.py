from app.core.networking.networking_coordinator import NetworkingCoordinator


def test_networking_coordinator():
    network = NetworkingCoordinator()

    network.add_connection(
        "node_001",
        {
            "host": "127.0.0.1",
            "status": "active"
        }
    )

    assert network.get_connection(
        "node_001"
    )["status"] == "active"

    network.publish_message(
        "events",
        {
            "event": "node_ready"
        }
    )

    message = network.consume_message(
        "events"
    )

    assert message["event"] == "node_ready"

    network.add_route(
        "node_002",
        {
            "host": "127.0.0.2"
        }
    )

    assert network.get_route(
        "node_002"
    )["host"] == "127.0.0.2"

    network.set_policy(
        "secure_mode",
        True
    )

    assert network.get_policy(
        "secure_mode"
    ) is True

    status = network.status()

    assert status["connections"]["active_connections"] == 1
    assert status["message_bus"]["messages"] == 0
    assert status["routes"]["routes"] == 1
    assert status["policies"]["policies_count"] == 1

    print("PASS | Networking Coordinator")


if __name__ == "__main__":
    test_networking_coordinator()
