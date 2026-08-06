class ContactsManager:

    def __init__(self):
        self.contacts = {}

    def add(self, name, email):

        self.contacts[name] = {
            "name": name,
            "email": email
        }

        return {
            "status": "contact_added"
        }

    def info(self, name):

        return {
            "status": "contact_ready",
            "contact": self.contacts.get(name)
        }
