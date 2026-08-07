from app.core.api_gateway.response.response_formatter import ResponseFormatter

formatter = ResponseFormatter()

result = formatter.format(
    {"report": "Enterprise AI Weekly Report"}
)

print(result)

assert result["status"] == "response_formatted"
assert result["success"] is True

print("PASS | Response Formatter")
