class SlideManager:

    def __init__(self):
        self.presentations = {}

    def open(self, filename):

        self.presentations[filename] = {
            "name": filename,
            "slides": []
        }

        return {
            "status": "presentation_opened",
            "presentation": filename
        }

    def add_slide(self, filename, title):

        if filename in self.presentations:
            self.presentations[filename]["slides"].append(title)

        return {
            "status": "slide_added"
        }

    def info(self, filename):

        return {
            "status": "slide_manager_ready",
            "presentation": self.presentations.get(filename)
        }
