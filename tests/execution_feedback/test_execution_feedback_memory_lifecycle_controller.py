from app.core.execution_feedback.execution_feedback_memory_lifecycle_controller import (
    ExecutionFeedbackMemoryLifecycleController,
)

engine = ExecutionFeedbackMemoryLifecycleController()

positive = engine.control({
    "governance": 100,
    "audit": 100,
    "integrity": 100,
    "verification": 100,
    "validation": 100,
    "certification": 100,
    "lifecycle": 100,
    "orchestration": 100,
})

assert positive["status"] == "execution_feedback_memory_lifecycle_controller_completed"
controller = positive["memory_lifecycle_controller"]

assert controller["score"] == 100
assert controller["signal"] == "controller_approved"
assert controller["recommendation"] == "execute_and_retain_certified_memory"
assert controller["action"] == "execute_memory_lifecycle"
assert controller["benchmark"]["minimum"] == 90
assert controller["benchmark"]["maximum"] == 100

print("PASS | Phase 106 Memory Lifecycle Execution Controller Contract | Benchmark 90-100")
print(positive)

negative = engine.control({
    "governance": 89,
    "audit": 100,
    "integrity": 100,
    "verification": 100,
    "validation": 100,
    "certification": 100,
    "lifecycle": 100,
    "orchestration": 100,
})

negative_controller = negative["memory_lifecycle_controller"]

assert negative_controller["score"] == 89
assert negative_controller["score"] < 90
assert negative_controller["signal"] == "controller_rejected"
assert negative_controller["recommendation"] == "repair_memory_before_controller_execution"
assert negative_controller["action"] == "repair_memory"

print("PASS | Phase 106 Controller Below-90 Negative Path | Benchmark 90-100")
print(negative)
