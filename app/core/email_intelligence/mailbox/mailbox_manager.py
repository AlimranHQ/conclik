class MailboxManager:

    def __init__(self):
        self.mailboxes = {}

    def open(self, mailbox):

        self.mailboxes[mailbox] = {
            "name": mailbox,
            "emails": []
        }

        return {
            "status": "mailbox_opened",
            "mailbox": mailbox
        }

    def add_email(self, mailbox, subject):

        if mailbox in self.mailboxes:
            self.mailboxes[mailbox]["emails"].append(subject)

        return {
            "status": "email_added"
        }

    def info(self, mailbox):

        return {
            "status": "mailbox_ready",
            "mailbox": self.mailboxes.get(mailbox)
        }
