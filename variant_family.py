from lightspeed_api import LightspeedAPI
from variant_builder import VariantBuilder
from product_data import PRODUCT
from image_uploader import ImageUploader
from image_map import IMAGE_MAP

class VariantFamily:

    def __init__(self):

        self.api = LightspeedAPI()

    def create(self):

        builder = VariantBuilder()

        variants = builder.build(

            PRODUCT["attributes"],

            PRODUCT["price"],

            PRODUCT["sku_prefix"]

        )

        upload_jobs = []

        api_variants = []

        for variant in variants:

            upload_jobs.append({

                "color": variant["meta"]["Color"]

            })

            api_variant = variant.copy()

            del api_variant["meta"]

            api_variants.append(api_variant)

        payload = {

            "name": PRODUCT["name"],

            "description": PRODUCT["description"],

            "variants": api_variants

        }

        response = self.api.post(

            "products",

            payload

        )

        print(response)

        uploader = ImageUploader()

        product_ids = response["data"]

        for product_id, job in zip(product_ids, upload_jobs):

            image = IMAGE_MAP[job["color"]]

            print(f"Uploading {image} -> {product_id}")

            uploader.upload(

                product_id,

                image

            )