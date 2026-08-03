from app.core.cluster_management.cluster_manager import ClusterManager


def test_cluster_manager():
    manager = ClusterManager()

    node = manager.add_node(
        node_id="node-1",
        host="127.0.0.1",
        port=8000,
    )

    assert node.node_id == "node-1"

    assert manager.heartbeat("node-1") is True
    assert len(manager.online_nodes()) == 1

    manager.remove_node("node-1")
    assert manager.registry.get("node-1") is None

    print("PASS | Cluster Manager")
