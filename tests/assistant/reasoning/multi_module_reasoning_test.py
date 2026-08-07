from app.core.assistant.reasoning.multi_module_reasoning import MultiModuleReasoning

reasoning = MultiModuleReasoning()

result = reasoning.analyze(
    "Find Enterprise AI weekly report"
)

print(result)

assert result["status"] == "reasoning_completed"
assert result["success"] is True
assert len(result["modules_used"]) == 3

print("PASS | Multi-Module Reasoning Engine")
