from app.core.consensus.consensus_orchestrator import ConsensusOrchestrator


def test_consensus_orchestrator():
    orchestrator = ConsensusOrchestrator()

    leader = orchestrator.elect_leader(
        "node-1"
    )

    assert leader["leader"] == "node-1"
    assert leader["status"] == "elected"

    result = orchestrator.execute(
        {
            "command": "replicate",
            "target": "cluster",
        }
    )

    assert result["status"] == "accepted"
    assert result["leader"] == "node-1"

    status = orchestrator.status()

    assert status["leader"] == "node-1"
    assert status["term"] == 1

    print("PASS | Consensus Orchestrator")


if __name__ == "__main__":
    test_consensus_orchestrator()
