class ParagraphAnalyzer:

    def analyze(self, text):

        words = text.split()

        return {
            "status": "paragraph_analyzed",
            "characters": len(text),
            "words": len(words),
            "empty": len(words) == 0
        }
