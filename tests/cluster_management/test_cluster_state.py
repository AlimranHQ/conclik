from app.core.cluster_management.cluster_manager import ClusterManager


def test_cluster_state_leader():
    manager = ClusterManager()

    manager.add_node(
        node_id="node-2",
        host="127.0.0.2",
        port=8001,
    )

    manager.add_node(
        node_id="node-1",
        host="127.0.0.1",
        port=8000,
    )

    manager.heartbeat("node-1")
    manager.heartbeat("node-2")

    leader = manager.elect_leader()

    assert leader is not None
    assert leader.node_id == "node-1"
    assert manager.state.leader_id == "node-1"

    print("PASS | Cluster State Leader Election")


if __name__ == "__main__":
    test_cluster_state_leader()
