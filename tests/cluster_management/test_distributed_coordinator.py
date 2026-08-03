from app.core.cluster_management.cluster_orchestrator import ClusterOrchestrator


def test_distributed_coordinator():
    orchestrator = ClusterOrchestrator()

    orchestrator.start_cluster()

    orchestrator.cluster_manager.add_node(
        node_id="node-1",
        host="127.0.0.1",
        port=8000,
    )

    orchestrator.cluster_manager.heartbeat("node-1")
    orchestrator.elect_leader()

    result = orchestrator.coordinate(
        "sync_state",
        {
            "version": "1.0"
        },
    )

    assert result["command"] == "sync_state"
    assert result["leader"] == "node-1"
    assert result["status"] == "accepted"

    broadcast = orchestrator.broadcast(
        "cluster_update",
        {
            "action": "refresh"
        },
    )

    assert "node-1" in broadcast["target_nodes"]
    assert broadcast["status"] == "broadcasted"

    print("PASS | Distributed Coordinator")


if __name__ == "__main__":
    test_distributed_coordinator()
