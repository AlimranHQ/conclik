from app.core.skill_marketplace.activation.skill_activation_manager import SkillActivationManager

manager = SkillActivationManager()

manager.activate("graphics_design")

result = manager.status("graphics_design")

print(result)

assert result["status"] == "activation_status_ready"
assert result["active"] is True

manager.deactivate("graphics_design")

result = manager.status("graphics_design")

assert result["active"] is False

print("PASS | Skill Activation Manager")
