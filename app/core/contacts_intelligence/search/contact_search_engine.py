class ContactSearchEngine:

    def search(self, contacts, keyword):

        matches = [
            contact for contact in contacts
            if keyword.lower() in contact["name"].lower()
        ]

        return {
            "status": "contacts_found",
            "keyword": keyword,
            "results": matches,
            "count": len(matches)
        }
