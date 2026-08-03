from app.core.cluster_management.cluster_manager import ClusterManager


def test_cluster_metrics():
    manager = ClusterManager()

    manager.add_node(
        node_id="node-1",
        host="127.0.0.1",
        port=8000,
    )

    manager.heartbeat("node-1")
    manager.elect_leader()

    metrics = manager.get_metrics()

    assert metrics["total_nodes"] == 1
    assert metrics["online_nodes"] == 1
    assert metrics["leader_id"] == "node-1"
    assert metrics["cluster_status"] == "active"

    print("PASS | Cluster Metrics")


if __name__ == "__main__":
    test_cluster_metrics()
