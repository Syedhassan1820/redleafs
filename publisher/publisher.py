from builders.product_builder import ProductBuilder
from images.service import ImageService

from retail.products import Products


class Publisher:

    def __init__(self, product):

        self.product = product

        self.products = Products()

        self.image_service = ImageService()

    def publish(self):

        # Build product payload
        payload = ProductBuilder(self.product).build()

        print("\n" + "=" * 70)
        print("Creating Product...")
        print("=" * 70)

        # Create product
        response = self.products.create(payload)

        import json

        print("\n========== CREATE RESPONSE ==========")
        print(type(response))
        print(json.dumps(response, indent=4))
        print("=====================================\n")

        # If product already exists, use the existing parent product ID
        if isinstance(response, dict):

            if "data" in response and len(response["data"]) > 0:

                # Successful creation
                parent_product_id = response["data"][0]["id"]

            elif "fields" in response and "name_existing_id" in response["fields"]:

                # Product already exists
                parent_product_id = response["fields"]["name_existing_id"]

                print("\nProduct already exists.")
                print(f"Using existing product: {parent_product_id}")

            else:

                print("\nUnable to determine parent product ID.")
                return response

        else:

            print("\nUnexpected API response.")
            return response

        print("\n" + "=" * 70)
        print("Uploading Product Images...")
        print("=" * 70)

        # Upload parent gallery images
        self.image_service.upload(
            parent_product_id,
            payload["variants"]
        )

        print("\n" + "=" * 70)
        print("Publishing Complete")
        print("=" * 70)

        return response