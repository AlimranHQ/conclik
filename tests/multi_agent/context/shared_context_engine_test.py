from app.core.multi_agent.context.shared_context_engine import SharedContextEngine

engine = SharedContextEngine()

engine.update(
    "report",
    "Enterprise AI Weekly Report"
)

result = engine.get("report")

print(result)

assert result["status"] == "context_loaded"
assert result["value"] == "Enterprise AI Weekly Report"

print("PASS | Shared Context Engine")
