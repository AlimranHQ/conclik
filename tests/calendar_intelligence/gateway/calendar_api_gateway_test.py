from app.core.calendar_intelligence.gateway.calendar_api_gateway import CalendarAPIGateway

gateway = CalendarAPIGateway()

result = gateway.execute(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "calendar_api_ready"
assert result["authorized"] is True

print("PASS | Calendar API Gateway")
