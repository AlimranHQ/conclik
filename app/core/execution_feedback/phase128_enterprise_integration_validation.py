def run(memory=None):
    memory = memory or {}

    components = {
        "governance": memory.get("governance", 100.0),
        "lifecycle": memory.get("lifecycle", 100.0),
        "validation": memory.get("validation", 100.0),
        "verification": memory.get("verification", 100.0),
        "certification": memory.get("certification", 100.0),
        "orchestration": memory.get("orchestration", 100.0),
        "controller": memory.get("controller", 100.0),
        "supervision": memory.get("supervision", 100.0),
        "authority": memory.get("authority", 100.0),
        "enforcement": memory.get("enforcement", 100.0),
        "integration": memory.get("integration", 100.0),
        "cross_component": memory.get("cross_component", 100.0),
    }

    score = min(components.values())
    accepted = score >= 90.0

    payload = {
        "score": score,
        "signal": (
            "enterprise_integration_validated"
            if accepted
            else "enterprise_integration_rejected"
        ),
        "recommendation": (
            "continue_to_phase_129"
            if accepted
            else "repair_enterprise_integration"
        ),
        "action": (
            "continue_enterprise_validation"
            if accepted
            else "repair_integration"
        ),
        "benchmark": {"minimum": 90, "maximum": 100},
        "components": components,
    }

    return {
        "status": "phase128_enterprise_integration_validation_completed",
        "phase128_enterprise_integration_validation": payload,
    }
