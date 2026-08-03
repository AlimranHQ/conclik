from app.core.cluster_management.cluster_state import ClusterState
from app.core.cluster_management.consensus_adapter import ConsensusAdapter
from app.core.consensus.consensus_engine import ConsensusEngine


def test_consensus_adapter():
    state = ClusterState()
    engine = ConsensusEngine()

    state.set_leader("node-1")

    adapter = ConsensusAdapter(
        engine,
        state,
    )

    assert adapter.validate(
        {
            "command": "replicate"
        }
    )

    status = adapter.status()

    assert status["leader"] == "node-1"
    assert status["state"] == "leader_active"

    print("PASS | Consensus Adapter")


if __name__ == "__main__":
    test_consensus_adapter()
