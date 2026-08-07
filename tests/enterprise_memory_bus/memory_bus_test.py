from app.core.enterprise_memory_bus.memory_bus import EnterpriseMemoryBus

bus = EnterpriseMemoryBus()

bus.publish(
    "ExperienceDecisionPipeline",
    {
        "goal": "EnterpriseAGIDecision",
        "strategy": "continue_current_strategy"
    }
)

result = bus.read_all()

print(result)

assert result["status"] == "memory_events_available"
assert result["events"][0]["stored"] is True

print("PASS | Enterprise Memory Bus Foundation")
