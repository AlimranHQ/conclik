from app.core.consensus.consensus_orchestrator import ConsensusOrchestrator
from app.core.consensus.runtime_consensus import RuntimeConsensus


def test_runtime_consensus():
    orchestrator = ConsensusOrchestrator()

    runtime = RuntimeConsensus(
        orchestrator
    )

    leader = runtime.ensure_leader(
        "node-1"
    )

    assert leader["leader"] == "node-1"

    result = runtime.dispatch(
        {
            "action": "execute_task",
            "task": "sync",
        }
    )

    assert result["status"] == "accepted"
    assert result["leader"] == "node-1"

    health = runtime.health()

    assert health["leader"] == "node-1"
    assert health["term"] == 1

    print("PASS | Runtime Consensus")


if __name__ == "__main__":
    test_runtime_consensus()
