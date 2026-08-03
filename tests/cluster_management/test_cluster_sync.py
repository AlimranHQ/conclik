from app.core.cluster_management.cluster_manager import ClusterManager


def test_cluster_sync():
    manager = ClusterManager()

    manager.add_node(
        node_id="node-1",
        host="127.0.0.1",
        port=8000,
    )

    manager.heartbeat("node-1")
    manager.elect_leader()

    exported = manager.export_cluster_state()

    assert exported["cluster_status"] == "active"
    assert exported["leader_id"] == "node-1"
    assert len(exported["nodes"]) == 1

    new_manager = ClusterManager()

    new_manager.import_cluster_state(exported)

    assert new_manager.state.cluster_status == "active"
    assert new_manager.state.leader_id == "node-1"

    print("PASS | Cluster Sync")


if __name__ == "__main__":
    test_cluster_sync()
