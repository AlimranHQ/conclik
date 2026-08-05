from app.core.trust.showcase.capability_showcase import CapabilityShowcase

def test_showcase():

    showcase = CapabilityShowcase()

    result = showcase.list_capabilities()

    print(result)

    assert result["status"] == "capabilities_ready"
    assert result["total"] >= 4

if __name__ == "__main__":
    test_showcase()
    print("PASS | Capability Showcase")
