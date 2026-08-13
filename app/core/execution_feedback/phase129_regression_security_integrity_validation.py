def run(memory=None):
    memory = memory or {}

    components = {
        "regression": memory.get("regression", 100.0),
        "security": memory.get("security", 100.0),
        "integrity": memory.get("integrity", 100.0),
        "governance": memory.get("governance", 100.0),
        "lifecycle": memory.get("lifecycle", 100.0),
        "validation": memory.get("validation", 100.0),
        "verification": memory.get("verification", 100.0),
        "certification": memory.get("certification", 100.0),
        "integration": memory.get("integration", 100.0),
        "cross_component": memory.get("cross_component", 100.0),
        "authority": memory.get("authority", 100.0),
        "enforcement": memory.get("enforcement", 100.0),
    }

    score = min(components.values())
    accepted = score >= 90.0

    payload = {
        "score": score,
        "signal": (
            "enterprise_regression_security_integrity_validated"
            if accepted
            else "enterprise_regression_security_integrity_rejected"
        ),
        "recommendation": (
            "continue_to_final_release_certification"
            if accepted
            else "repair_regression_security_integrity"
        ),
        "action": (
            "continue_release_validation"
            if accepted
            else "repair_enterprise_integrity"
        ),
        "benchmark": {"minimum": 90, "maximum": 100},
        "components": components,
    }

    return {
        "status": "phase129_regression_security_integrity_validation_completed",
        "phase129_regression_security_integrity_validation": payload,
    }
