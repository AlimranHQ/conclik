from app.core.excel_intelligence.loader.excel_loader import ExcelLoader

loader = ExcelLoader()

loader.load("sales_report.xlsx")

result = loader.list()

print(result)

assert result["status"] == "excel_loader_ready"
assert "sales_report.xlsx" in result["files"]

print("PASS | Excel Loader Foundation")
