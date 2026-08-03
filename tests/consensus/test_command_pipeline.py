from app.core.consensus.consensus_orchestrator import ConsensusOrchestrator
from app.core.consensus.runtime_consensus import RuntimeConsensus
from app.core.consensus.command_pipeline import CommandPipeline


def test_command_pipeline():
    orchestrator = ConsensusOrchestrator()

    runtime = RuntimeConsensus(
        orchestrator
    )

    runtime.ensure_leader(
        "node-1"
    )

    pipeline = CommandPipeline(
        runtime
    )

    result = pipeline.process(
        {
            "action": "deploy_runtime",
            "version": "10.21",
        }
    )

    assert result["status"] == "accepted"
    assert result["leader"] == "node-1"

    health = pipeline.health()

    assert health["leader"] == "node-1"
    assert health["term"] == 1

    print("PASS | Command Pipeline")


if __name__ == "__main__":
    test_command_pipeline()
