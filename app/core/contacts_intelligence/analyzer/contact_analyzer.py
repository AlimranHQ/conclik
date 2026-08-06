class ContactAnalyzer:

    def analyze(self, name, email, phone):

        return {
            "status": "contact_analyzed",
            "name": name,
            "email": email,
            "phone": phone,
            "has_email": bool(email),
            "has_phone": bool(phone)
        }
