from app.core.excel_intelligence.gateway.excel_api_gateway import ExcelAPIGateway

gateway = ExcelAPIGateway()

result = gateway.execute(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "excel_api_ready"
assert result["authorized"] is True

print("PASS | Excel API Gateway")
