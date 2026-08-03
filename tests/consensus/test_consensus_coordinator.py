from app.core.consensus.consensus_engine import ConsensusEngine
from app.core.consensus.consensus_coordinator import ConsensusCoordinator


def test_consensus_coordinator():
    engine = ConsensusEngine()

    coordinator = ConsensusCoordinator(
        engine
    )

    result = coordinator.elect_leader(
        "node-1"
    )

    assert result["leader"] == "node-1"
    assert result["status"] == "elected"
    assert result["term"] == 1

    command = coordinator.approve_command(
        {
            "action": "replicate_state"
        }
    )

    assert command["approved"] is True
    assert command["leader"] == "node-1"

    status = coordinator.status()

    assert status["leader"] == "node-1"

    print("PASS | Consensus Coordinator")


if __name__ == "__main__":
    test_consensus_coordinator()
