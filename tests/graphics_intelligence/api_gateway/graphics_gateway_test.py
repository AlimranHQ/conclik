from app.core.graphics_intelligence.api_gateway.graphics_gateway import GraphicsGateway

gateway = GraphicsGateway()

result = gateway.request("Create AI startup logo")

print(result)

assert result["status"] == "graphics_api_ready"
assert result["quality"]["status"] == "quality_analysis_ready"

print("PASS | Graphics API Gateway")
