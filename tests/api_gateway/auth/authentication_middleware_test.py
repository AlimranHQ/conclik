from app.core.api_gateway.auth.authentication_middleware import AuthenticationMiddleware

auth = AuthenticationMiddleware()

result = auth.authenticate("enterprise_token")

print(result)

assert result["status"] == "authentication_completed"
assert result["authorized"] is True

print("PASS | Authentication Middleware")
