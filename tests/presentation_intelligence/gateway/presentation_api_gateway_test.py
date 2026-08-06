from app.core.presentation_intelligence.gateway.presentation_api_gateway import PresentationAPIGateway

gateway = PresentationAPIGateway()

result = gateway.execute(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "presentation_api_ready"
assert result["authorized"] is True

print("PASS | Presentation API Gateway")
