from app.core.security_foundation.middleware.runtime_security_middleware import RuntimeSecurityMiddleware


middleware = RuntimeSecurityMiddleware()

result = middleware.execute(
    "enterprise_admin",
    "graphics_design",
    "generate",
    "Create AI logo"
)

print(result)

assert result["status"] == "secure_execution_allowed"

print("PASS | Runtime Security Middleware")
