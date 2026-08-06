from app.core.excel_intelligence.worksheet.worksheet_analyzer import WorksheetAnalyzer

analyzer = WorksheetAnalyzer()

result = analyzer.analyze(
    "January",
    120,
    8
)

print(result)

assert result["status"] == "worksheet_analyzed"
assert result["rows"] == 120
assert result["columns"] == 8
assert result["cells"] == 960

print("PASS | Worksheet Analyzer")
