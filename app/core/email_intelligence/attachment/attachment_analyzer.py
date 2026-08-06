class AttachmentAnalyzer:

    def analyze(self, filename, filetype, size_kb):

        return {
            "status": "attachment_analyzed",
            "filename": filename,
            "filetype": filetype,
            "size_kb": size_kb,
            "supported": filetype in [
                "pdf",
                "docx",
                "xlsx",
                "pptx",
                "png",
                "jpg"
            ]
        }
