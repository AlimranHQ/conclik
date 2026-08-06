class ImageAnalyzer:

    def analyze(self, image_name, width, height):

        return {
            "status": "image_analyzed",
            "image": image_name,
            "width": width,
            "height": height,
            "resolution": f"{width}x{height}"
        }
