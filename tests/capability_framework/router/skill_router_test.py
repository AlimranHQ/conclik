from app.core.capability_framework.router.skill_router import SkillRouter

router = SkillRouter()

result = router.route("word")

print(result)

assert result["status"] == "skill_loaded"
assert result["skill"] == "word"

print("PASS | Skill Router")
