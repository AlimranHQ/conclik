class EmailParser:

    def parse(self, sender, subject, body):

        return {
            "status": "email_parsed",
            "sender": sender,
            "subject": subject,
            "characters": len(body),
            "words": len(body.split()),
            "empty": len(body.strip()) == 0
        }
