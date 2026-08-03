from app.core.consensus.consensus_orchestrator import ConsensusOrchestrator
from app.core.consensus.runtime_consensus import RuntimeConsensus
from app.core.consensus.command_pipeline import CommandPipeline
from app.core.consensus.command_router import CommandRouter
from app.core.consensus.execution_gateway import ExecutionGateway


def test_execution_gateway():
    orchestrator = ConsensusOrchestrator()

    runtime = RuntimeConsensus(orchestrator)
    runtime.ensure_leader("node-1")

    pipeline = CommandPipeline(runtime)
    router = CommandRouter(pipeline)
    gateway = ExecutionGateway(router)

    result = gateway.execute(
        {
            "action": "start_runtime",
            "runtime": "distributed",
        }
    )

    assert result["status"] == "accepted"
    assert result["leader"] == "node-1"
    assert result["route"] == "consensus_pipeline"

    health = gateway.health()

    assert health["leader"] == "node-1"
    assert health["term"] == 1

    print("PASS | Execution Gateway")


if __name__ == "__main__":
    test_execution_gateway()
