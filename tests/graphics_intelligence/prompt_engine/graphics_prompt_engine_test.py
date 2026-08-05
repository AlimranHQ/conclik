from app.core.graphics_intelligence.prompt_engine.graphics_prompt_engine import GraphicsPromptEngine

engine = GraphicsPromptEngine()

result = engine.generate("AI company logo")

print(result)

assert result["status"] == "prompt_ready"
assert result["style"] == "modern"
assert result["quality"] == "high"

print("PASS | Graphics Prompt Engine")
