from app.core.security_foundation.testing.security_test_framework import SecurityTestFramework


framework = SecurityTestFramework()

result = framework.register(
    "security_manager_check",
    "PASS"
)

print(result)

summary = framework.summary()

print(summary)

assert result["status"] == "security_test_registered"
assert summary["passed"] == 1

print("PASS | Security Testing Framework")
