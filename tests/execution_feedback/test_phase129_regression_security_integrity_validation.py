from app.core.execution_feedback.phase129_regression_security_integrity_validation import run

key = "phase129_regression_security_integrity_validation"

positive = run()
p = positive[key]

print("PASS | Phase 129 Regression Security Integrity Contract | Benchmark 90-100")
print(positive)

assert p["score"] == 100.0
assert p["action"] == "continue_release_validation"

negative = run({
    "security": 89.0
})
n = negative[key]

print("PASS | Phase 129 Security Below-90 Negative Path | Benchmark 90-100")
print(negative)

assert n["score"] == 89.0
assert n["action"] == "repair_enterprise_integrity"

print("PASS | Phase 129 Full Regression Security and Integrity Validation")
