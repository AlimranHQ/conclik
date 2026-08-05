from pathlib import Path


class DocumentDiscovery:

    BASE = Path("docs/architecture")

    def scan(self):

        documents = []

        if self.BASE.exists():

            for file in sorted(self.BASE.glob("*.md")):

                documents.append({
                    "name": file.stem,
                    "file": file.name,
                    "path": str(file)
                })

        return {
            "status": "discovery_completed",
            "total": len(documents),
            "documents": documents
        }
