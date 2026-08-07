import asyncio

from app.core.self_reflection.reflection_knowledge_generator import (
    ReflectionKnowledgeGenerator,
)


async def run():

    generator = ReflectionKnowledgeGenerator()

    result = await generator.generate(
        {
            "score": 95
        }
    )

    print(result)

    assert result["status"] == "knowledge_generated"
    assert result["knowledge"]["score"] == 95
    assert result["knowledge"]["confidence"] > 0.9
    assert "insight" in result["knowledge"]
    assert "recommended_action" in result["knowledge"]

    print("PASS | Reflection Knowledge Generator")


asyncio.run(run())
