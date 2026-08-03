from app.core.consensus.consensus_engine import ConsensusEngine


def test_consensus_engine():
    engine = ConsensusEngine()

    engine.set_leader("node-1")

    status = engine.get_status()

    assert status["leader"] == "node-1"
    assert status["term"] == 1
    assert status["state"] == "leader_active"

    assert engine.validate_command(
        {
            "command": "sync"
        }
    )

    print("PASS | Consensus Engine")


if __name__ == "__main__":
    test_consensus_engine()
