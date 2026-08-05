from app.core.executive_ai.synthesis.knowledge_synthesizer import KnowledgeSynthesizer

result = KnowledgeSynthesizer().synthesize()

print(result)

assert result["status"] == "knowledge_synthesized"

assert len(result["sections"]) == 8

print("PASS | Knowledge Synthesizer")
