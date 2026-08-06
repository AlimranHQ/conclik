class PresentationLoader:

    def __init__(self):
        self.presentations = []

    def load(self, filename):

        self.presentations.append(filename)

        return {
            "status": "presentation_loaded",
            "file": filename
        }

    def list(self):

        return {
            "status": "presentation_loader_ready",
            "files": self.presentations
        }
