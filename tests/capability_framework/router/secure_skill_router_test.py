from app.core.capability_framework.router.secure_skill_router import SecureSkillRouter


router = SecureSkillRouter()

result = router.route(
    "graphics_design"
)

print(result)

assert result["status"] == "skill_routed_securely"
assert result["security"]["authorized"] is True

print("PASS | Secure Skill Router")
