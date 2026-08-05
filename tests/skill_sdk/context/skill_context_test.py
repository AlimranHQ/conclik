from app.core.skill_sdk.context.skill_context import SkillContext

context = SkillContext(
    user="enterprise_admin",
    request="Generate graphics",
    metadata={"skill": "graphics"}
)

result = context.export()

print(result)

assert result["status"] == "context_ready"
assert result["user"] == "enterprise_admin"
assert result["metadata"]["skill"] == "graphics"

print("PASS | Skill Context")
