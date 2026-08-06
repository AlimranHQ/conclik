class EntityExtractor:

    def extract(self, text):

        entities = []

        words = text.split()

        for word in words:
            if word[:1].isupper():
                entities.append(word)

        return {
            "status": "entities_extracted",
            "entities": entities,
            "count": len(entities)
        }
