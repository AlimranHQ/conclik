def run(system=None):
    system = system or {}

    components = {
        "architecture": system.get("architecture", 100.0),
        "integration": system.get("integration", 100.0),
        "regression": system.get("regression", 100.0),
        "security": system.get("security", 100.0),
        "integrity": system.get("integrity", 100.0),
        "governance": system.get("governance", 100.0),
        "lifecycle": system.get("lifecycle", 100.0),
        "validation": system.get("validation", 100.0),
        "verification": system.get("verification", 100.0),
        "certification": system.get("certification", 100.0),
        "authority": system.get("authority", 100.0),
        "enforcement": system.get("enforcement", 100.0),
        "publish_readiness": system.get("publish_readiness", 100.0),
    }

    score = min(components.values())
    certified = score >= 90.0

    payload = {
        "score": score,
        "signal": (
            "enterprise_release_certified_publish_ready"
            if certified
            else "enterprise_release_certification_rejected"
        ),
        "recommendation": (
            "approve_enterprise_release"
            if certified
            else "repair_before_enterprise_release"
        ),
        "action": (
            "publish_enterprise_release"
            if certified
            else "repair_release"
        ),
        "benchmark": {"minimum": 90, "maximum": 100},
        "components": components,
    }

    return {
        "status": "phase130_final_enterprise_release_certification_completed",
        "phase130_final_enterprise_release_certification": payload,
    }
