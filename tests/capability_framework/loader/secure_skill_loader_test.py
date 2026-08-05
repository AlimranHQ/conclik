from app.core.capability_framework.loader.secure_skill_loader import SecureSkillLoader


loader = SecureSkillLoader()

result = loader.load(
    "graphics_design"
)

print(result)

assert result["status"] == "skill_loaded_securely"
assert result["security"]["authorized"] is True

print("PASS | Secure Skill Loader")
