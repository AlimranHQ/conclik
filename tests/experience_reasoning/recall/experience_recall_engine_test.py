from app.core.experience_reasoning.recall.experience_recall_engine import ExperienceRecallEngine

engine = ExperienceRecallEngine()

engine.memory.remember(
    "EnterpriseAGIDecision",
    100,
    "continue_current_strategy"
)

result = engine.recall_best_strategy(
    "EnterpriseAGIDecision"
)

print(result)

assert result["status"] == "experience_recalled"
assert result["experience"]["strategy"] == "continue_current_strategy"

print("PASS | Experience Recall Engine Foundation")
