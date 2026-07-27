from images.image_builder import ImageBuilder
from images.uploader import ImageUploader
from images.verifier import ImageVerifier


class ImageService:

    def __init__(self):

        self.builder = ImageBuilder()

        self.uploader = ImageUploader()

        self.verifier = ImageVerifier()

    def upload(self, product_id, variants):

        uploads = self.builder.build(variants)

        for upload in uploads:

            self.uploader.upload(
                product_id,
                upload["image"]
            )

        if self.verifier.verify(product_id):

            print("✓ Gallery uploaded successfully")

        else:

            print("✗ Upload failed")