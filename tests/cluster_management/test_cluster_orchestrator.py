from app.core.cluster_management.cluster_orchestrator import ClusterOrchestrator


def test_cluster_orchestrator():
    orchestrator = ClusterOrchestrator()

    start = orchestrator.start_cluster()

    assert start["status"] == "cluster_started"

    orchestrator.cluster_manager.add_node(
        node_id="node-1",
        host="127.0.0.1",
        port=8000,
    )

    orchestrator.cluster_manager.heartbeat("node-1")

    leader = orchestrator.elect_leader()

    assert leader["leader"] == "node-1"

    metrics = orchestrator.health_check()

    assert metrics["total_nodes"] == 1
    assert metrics["leader_id"] == "node-1"

    snapshot = orchestrator.snapshot()

    assert len(snapshot["nodes"]) == 1

    print("PASS | Cluster Orchestrator")


if __name__ == "__main__":
    test_cluster_orchestrator()
