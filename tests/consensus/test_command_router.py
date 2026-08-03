from app.core.consensus.consensus_orchestrator import ConsensusOrchestrator
from app.core.consensus.runtime_consensus import RuntimeConsensus
from app.core.consensus.command_pipeline import CommandPipeline
from app.core.consensus.command_router import CommandRouter


def test_command_router():
    orchestrator = ConsensusOrchestrator()

    runtime = RuntimeConsensus(orchestrator)
    runtime.ensure_leader("node-1")

    pipeline = CommandPipeline(runtime)
    router = CommandRouter(pipeline)

    result = router.route(
        {
            "action": "deploy",
            "service": "cluster-runtime",
        }
    )

    assert result["route"] == "consensus_pipeline"
    assert result["status"] == "accepted"
    assert result["leader"] == "node-1"

    health = router.health()

    assert health["leader"] == "node-1"
    assert health["term"] == 1

    print("PASS | Command Router")


if __name__ == "__main__":
    test_command_router()
