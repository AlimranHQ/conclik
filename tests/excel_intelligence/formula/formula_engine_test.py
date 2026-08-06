from app.core.excel_intelligence.formula.formula_engine import FormulaEngine

engine = FormulaEngine()

result = engine.analyze("=SUM(A1:A10)")

print(result)

assert result["status"] == "formula_analyzed"
assert result["valid"] is True
assert result["type"] == "excel_formula"

print("PASS | Formula Engine Foundation")
