class PDFTableExtractor:

    def extract(self, table_name, rows, columns):

        return {
            "status": "pdf_table_extracted",
            "table": table_name,
            "rows": rows,
            "columns": columns,
            "cells": rows * columns
        }
