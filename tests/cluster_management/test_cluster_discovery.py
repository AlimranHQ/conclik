from app.core.cluster_management.cluster_manager import ClusterManager


def test_cluster_discovery():
    manager = ClusterManager()

    manager.add_node(
        node_id="node-1",
        host="127.0.0.1",
        port=8000,
    )

    manager.add_node(
        node_id="node-2",
        host="127.0.0.2",
        port=8001,
    )

    snapshot = manager.get_cluster_snapshot()

    assert len(snapshot["nodes"]) == 2
    assert snapshot["nodes"][0]["node_id"] == "node-1"
    assert snapshot["nodes"][1]["node_id"] == "node-2"

    print("PASS | Cluster Discovery")


if __name__ == "__main__":
    test_cluster_discovery()
