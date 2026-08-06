class ContactsLoader:

    def __init__(self):
        self.contacts = []

    def load(self, filename):

        self.contacts.append(filename)

        return {
            "status": "contacts_loaded",
            "file": filename
        }

    def list(self):

        return {
            "status": "contacts_loader_ready",
            "files": self.contacts
        }
