from app.core.cluster_management.cluster_manager import ClusterManager


def test_health_monitor():
    manager = ClusterManager()

    manager.add_node(
        node_id="node-1",
        host="127.0.0.1",
        port=8000,
    )

    manager.heartbeat("node-1")
    manager.check_health()

    assert len(manager.online_nodes()) == 1

    print("PASS | Health Monitor")


if __name__ == "__main__":
    test_health_monitor()
