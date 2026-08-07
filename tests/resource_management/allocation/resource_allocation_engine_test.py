from app.core.resource_management.allocation.resource_allocation_engine import ResourceAllocationEngine

engine = ResourceAllocationEngine()

engine.allocate(
    "KnowledgeService",
    "EnterpriseRuntime"
)

engine.allocate(
    "KnowledgeAgent",
    "MultiAgentRuntime"
)

result = engine.list_allocations()

print(result)

assert result["status"] == "allocations_available"
assert result["count"] == 2

print("PASS | Resource Allocation Engine Foundation")
