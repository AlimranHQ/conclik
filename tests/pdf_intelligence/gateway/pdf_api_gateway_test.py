from app.core.pdf_intelligence.gateway.pdf_api_gateway import PDFAPIGateway

gateway = PDFAPIGateway()

result = gateway.execute(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "pdf_api_ready"
assert result["authorized"] is True

print("PASS | PDF API Gateway")
