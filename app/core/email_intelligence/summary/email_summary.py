class EmailSummary:

    def generate(self, sender, subject):

        return {
            "status": "email_summary_generated",
            "sender": sender,
            "subject": subject,
            "summary": "AI summary generated for email.",
            "ai": True
        }
