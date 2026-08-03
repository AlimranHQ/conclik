from app.core.consensus.consensus_engine import ConsensusEngine
from app.core.consensus.consensus_coordinator import ConsensusCoordinator
from app.core.consensus.distributed_consensus import DistributedConsensus


def test_distributed_consensus():
    engine = ConsensusEngine()

    coordinator = ConsensusCoordinator(
        engine
    )

    coordinator.elect_leader(
        "node-1"
    )

    consensus = DistributedConsensus(
        coordinator
    )

    result = consensus.execute(
        {
            "action": "update_cluster_state"
        }
    )

    assert result["status"] == "accepted"
    assert result["leader"] == "node-1"

    state = consensus.state()

    assert state["leader"] == "node-1"

    print("PASS | Distributed Consensus")


if __name__ == "__main__":
    test_distributed_consensus()
