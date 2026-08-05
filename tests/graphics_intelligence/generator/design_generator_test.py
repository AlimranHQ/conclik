from app.core.graphics_intelligence.generator.design_generator import DesignGenerator

generator = DesignGenerator()

result = generator.generate("Create Conclik AI logo")

print(result)

assert result["status"] == "design_generation_ready"
assert result["design"]["type"] == "graphic"
assert result["design"]["quality"] == "high"

print("PASS | Design Generator")
