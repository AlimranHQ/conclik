from app.core.service_runtime.communication.service_communication import ServiceCommunication

communication = ServiceCommunication()

result = communication.send(
    "KnowledgeService",
    "SearchService",
    "Analyze Enterprise AI Report"
)

print(result)

assert result["status"] == "message_sent"
assert result["delivered"] is True

print("PASS | Service Communication Layer")
