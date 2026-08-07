from app.core.observability.logging.central_logger import CentralLogger

logger = CentralLogger()

logger.log(
    "INFO",
    "KnowledgeService",
    "Knowledge analysis completed"
)

result = logger.list_logs()

print(result)

assert result["status"] == "logs_available"
assert result["count"] == 1

print("PASS | Central Logging Foundation")
