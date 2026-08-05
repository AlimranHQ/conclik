class DocumentValidator:

    def validate(self, document):

        if not document:
            return {
                "status": "invalid",
                "approved": False,
                "reason": "document_missing"
            }

        version = document.get("version", "v11.x")
        file = document.get("file")
        title = document.get("title", document.get("name", "Unknown Document"))

        if not file:
            return {
                "status": "invalid",
                "approved": False,
                "reason": "missing_file"
            }

        return {
            "status": "validated",
            "approved": True,
            "title": title,
            "version": version,
            "file": file,
            "path": document.get("path", "")
        }
