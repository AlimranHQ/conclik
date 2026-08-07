from app.core.api_gateway.core.api_gateway_core import APIGatewayCore

gateway = APIGatewayCore()

result = gateway.handle(
    "/enterprise/report",
    "GET"
)

print(result)

assert result["status"] == "api_gateway_ready"
assert result["accepted"] is True

print("PASS | API Gateway Core")
