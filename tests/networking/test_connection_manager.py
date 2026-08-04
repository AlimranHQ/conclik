from app.core.networking.connection_manager import ConnectionManager


def test_connection_manager():
    manager = ConnectionManager()

    manager.add_connection(
        "node_001",
        {
            "host": "127.0.0.1",
            "port": 8000,
            "status": "active"
        }
    )

    manager.add_connection(
        "node_002",
        {
            "host": "127.0.0.2",
            "port": 8001,
            "status": "active"
        }
    )

    assert manager.is_connected(
        "node_001"
    ) is True

    connection = manager.get_connection(
        "node_001"
    )

    assert connection["port"] == 8000
    assert connection["status"] == "active"

    assert manager.is_connected(
        "unknown_node"
    ) is False

    manager.remove_connection(
        "node_002"
    )

    assert manager.is_connected(
        "node_002"
    ) is False

    status = manager.status()

    assert status["active_connections"] == 1

    print("PASS | Connection Manager")


if __name__ == "__main__":
    test_connection_manager()
