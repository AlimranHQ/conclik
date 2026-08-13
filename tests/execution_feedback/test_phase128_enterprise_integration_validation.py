from app.core.execution_feedback.phase128_enterprise_integration_validation import run

key = "phase128_enterprise_integration_validation"

positive = run()
p = positive[key]

print("PASS | Phase 128 Integration Contract | Benchmark 90-100")
print(positive)

assert p["score"] == 100.0
assert p["action"] == "continue_enterprise_validation"

negative = run({
    "cross_component": 89.0
})
n = negative[key]

print("PASS | Phase 128 Integration Below-90 Negative Path | Benchmark 90-100")
print(negative)

assert n["score"] == 89.0
assert n["action"] == "repair_integration"

print("PASS | Phase 128 Enterprise Integration and Cross-Component Validation")
