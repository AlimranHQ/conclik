from app.core.executive_ai.orchestrator.executive_ai import ExecutiveAI

engine = ExecutiveAI()

result = engine.answer("How do you protect enterprise data?")

print(result)

assert result["status"] == "executive_answer_ready"

print("PASS | Executive AI Orchestrator")
