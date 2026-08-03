"""
Distributed Orchestrator Result
Phase 10.19
"""


class DistributedResult:

    async def build(self, execution):

        return {
            "status": "distributed_result_ready",
            "execution": execution,
        }


distributed_result = DistributedResult()
