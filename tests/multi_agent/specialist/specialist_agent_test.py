from app.core.multi_agent.specialist.specialist_agent import SpecialistAgent

agent = SpecialistAgent()

result = agent.execute(
    "knowledge",
    "Analyze Enterprise AI Report"
)

print(result)

assert result["status"] == "specialist_task_completed"
assert result["success"] is True

print("PASS | Specialist Agent")
