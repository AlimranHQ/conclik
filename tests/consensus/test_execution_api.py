from app.core.consensus.consensus_orchestrator import ConsensusOrchestrator
from app.core.consensus.runtime_consensus import RuntimeConsensus
from app.core.consensus.command_pipeline import CommandPipeline
from app.core.consensus.command_router import CommandRouter
from app.core.consensus.execution_gateway import ExecutionGateway
from app.core.consensus.execution_api import ExecutionAPI


def test_execution_api():
    orchestrator = ConsensusOrchestrator()

    runtime = RuntimeConsensus(orchestrator)
    runtime.ensure_leader("node-1")

    pipeline = CommandPipeline(runtime)
    router = CommandRouter(pipeline)
    gateway = ExecutionGateway(router)
    api = ExecutionAPI(gateway)

    result = api.submit(
        {
            "action": "scale_cluster",
            "nodes": 3,
        }
    )

    assert result["status"] == "accepted"
    assert result["leader"] == "node-1"
    assert result["route"] == "consensus_pipeline"

    status = api.status()

    assert status["leader"] == "node-1"
    assert status["term"] == 1

    print("PASS | Execution API")


if __name__ == "__main__":
    test_execution_api()
