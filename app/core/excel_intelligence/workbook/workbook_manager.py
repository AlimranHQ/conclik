class WorkbookManager:

    def __init__(self):
        self.workbooks = {}

    def open(self, filename):

        self.workbooks[filename] = {
            "name": filename,
            "worksheets": []
        }

        return {
            "status": "workbook_opened",
            "workbook": filename
        }

    def add_sheet(self, filename, sheet):

        if filename in self.workbooks:
            self.workbooks[filename]["worksheets"].append(sheet)

        return {
            "status": "worksheet_added",
            "sheet": sheet
        }

    def info(self, filename):

        return {
            "status": "workbook_ready",
            "workbook": self.workbooks.get(filename)
        }
