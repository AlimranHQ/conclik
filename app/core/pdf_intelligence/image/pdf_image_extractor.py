class PDFImageExtractor:

    def extract(self, filename):

        return {
            "status": "pdf_images_extracted",
            "file": filename,
            "images": [
                {
                    "name": "page1_image1.png",
                    "width": 1024,
                    "height": 768
                }
            ],
            "total_images": 1
        }
