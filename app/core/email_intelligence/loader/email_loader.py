class EmailLoader:

    def __init__(self):
        self.emails = []

    def load(self, filename):

        self.emails.append(filename)

        return {
            "status": "email_loaded",
            "file": filename
        }

    def list(self):

        return {
            "status": "email_loader_ready",
            "files": self.emails
        }
