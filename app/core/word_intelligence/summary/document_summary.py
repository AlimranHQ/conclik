class DocumentSummary:

    def generate(self, title, paragraphs):

        return {
            "status": "summary_generated",
            "title": title,
            "paragraphs": paragraphs,
            "summary": f"AI summary generated for '{title}'",
            "ai": True
        }
