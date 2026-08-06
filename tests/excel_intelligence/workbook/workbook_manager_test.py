from app.core.excel_intelligence.workbook.workbook_manager import WorkbookManager

manager = WorkbookManager()

manager.open("sales_report.xlsx")
manager.add_sheet("sales_report.xlsx", "January")

result = manager.info("sales_report.xlsx")

print(result)

assert result["status"] == "workbook_ready"
assert "January" in result["workbook"]["worksheets"]

print("PASS | Workbook Manager")
