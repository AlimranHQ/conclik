from app.core.email_intelligence.gateway.email_api_gateway import EmailAPIGateway

gateway = EmailAPIGateway()

result = gateway.execute(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "email_api_ready"
assert result["authorized"] is True

print("PASS | Email API Gateway")
