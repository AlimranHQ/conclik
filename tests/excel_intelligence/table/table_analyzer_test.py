from app.core.excel_intelligence.table.table_analyzer import TableAnalyzer

analyzer = TableAnalyzer()

result = analyzer.analyze(
    "SalesTable",
    250,
    12
)

print(result)

assert result["status"] == "table_analyzed"
assert result["rows"] == 250
assert result["columns"] == 12
assert result["cells"] == 3000

print("PASS | Table Intelligence Foundation")
