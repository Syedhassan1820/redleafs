from retail.images import Images


class ImageUploader:

    def __init__(self):

        self.api = Images()

    def upload(self, product_id, image_path):

        print(f"Uploading {image_path}")

        return self.api.upload(
            product_id,
            image_path
        )