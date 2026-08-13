from app.core.execution_feedback.execution_feedback_memory_lifecycle import (
    ExecutionFeedbackMemoryLifecycle,
)


engine = ExecutionFeedbackMemoryLifecycle()

result = engine.manage()

assert result["status"] == "execution_feedback_memory_lifecycle_completed"
lifecycle = result["memory_lifecycle"]

assert lifecycle["score"] >= 90
assert lifecycle["signal"] == "lifecycle_approved"
assert lifecycle["recommendation"] == "retain_and_reuse_certified_memory"
assert lifecycle["action"] == "retain_memory"

print(
    "PASS | Phase 104 Memory Lifecycle Intelligence Contract | Benchmark 90-100"
)
print(result)

negative = engine.manage(governance_score=89)

negative_lifecycle = negative["memory_lifecycle"]

assert negative_lifecycle["score"] < 90
assert negative_lifecycle["signal"] == "lifecycle_rejected"
assert (
    negative_lifecycle["recommendation"]
    == "repair_memory_before_lifecycle_progression"
)
assert negative_lifecycle["action"] == "repair_memory"

print(
    "PASS | Phase 104 Lifecycle Below-90 Negative Path | Benchmark 90-100"
)
print(negative)
