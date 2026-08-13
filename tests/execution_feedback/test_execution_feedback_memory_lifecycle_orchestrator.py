from app.core.execution_feedback.execution_feedback_memory_lifecycle_orchestrator import (
    ExecutionFeedbackMemoryLifecycleOrchestrator,
)

engine = ExecutionFeedbackMemoryLifecycleOrchestrator()

result = engine.orchestrate()

orchestration = result["memory_lifecycle_orchestration"]

assert result["status"] == "execution_feedback_memory_lifecycle_orchestration_completed"
assert orchestration["score"] >= 90
assert orchestration["score"] <= 100
assert orchestration["signal"] == "orchestration_approved"
assert orchestration["recommendation"] == "orchestrate_and_retain_certified_memory"
assert orchestration["action"] == "orchestrate_memory"
assert orchestration["benchmark"]["minimum"] == 90
assert orchestration["benchmark"]["maximum"] == 100

print(
    "PASS | Phase 105 Memory Lifecycle Orchestration Intelligence Contract | Benchmark 90-100"
)
print(result)

negative_result = engine.orchestrate(
    governance=89,
    audit=100,
    integrity=100,
    verification=100,
    validation=100,
    certification=100,
    lifecycle=100,
)

negative_orchestration = negative_result["memory_lifecycle_orchestration"]

assert negative_orchestration["score"] < 90
assert negative_orchestration["signal"] == "orchestration_rejected"
assert negative_orchestration["recommendation"] == "repair_memory_before_orchestration"
assert negative_orchestration["action"] == "repair_memory"

print(
    "PASS | Phase 105 Orchestration Below-90 Negative Path | Benchmark 90-100"
)
print(negative_result)
