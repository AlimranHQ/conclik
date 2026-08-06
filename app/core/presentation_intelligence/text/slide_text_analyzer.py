class SlideTextAnalyzer:

    def analyze(self, title, content):

        return {
            "status": "slide_text_analyzed",
            "title": title,
            "characters": len(content),
            "words": len(content.split()),
            "empty": len(content.strip()) == 0
        }
