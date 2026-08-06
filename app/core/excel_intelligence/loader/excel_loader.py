class ExcelLoader:

    def __init__(self):
        self.loaded_files = []

    def load(self, filename):

        self.loaded_files.append(filename)

        return {
            "status": "excel_loaded",
            "file": filename
        }

    def list(self):

        return {
            "status": "excel_loader_ready",
            "files": self.loaded_files
        }
