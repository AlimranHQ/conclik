class FormulaEngine:

    def analyze(self, formula):

        return {
            "status": "formula_analyzed",
            "formula": formula,
            "type": "excel_formula",
            "valid": formula.startswith("=")
        }
