class SlideImageAnalyzer:

    def analyze(self, image_name):

        return {
            "status": "slide_image_analyzed",
            "image": image_name,
            "width": 1280,
            "height": 720,
            "resolution": "1280x720"
        }
