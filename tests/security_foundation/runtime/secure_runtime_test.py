from app.core.security_foundation.runtime.secure_runtime import SecureRuntime

runtime = SecureRuntime()

result = runtime.execute(
    "graphics_design",
    "Create AI logo"
)

print(result)

assert result["status"] == "secure_execution_ready"
assert result["authorization"]["authorized"] is True

print("PASS | Secure Runtime Integration")
