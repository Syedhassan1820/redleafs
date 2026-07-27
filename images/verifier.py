from retail.products import Products


class ImageVerifier:

    def __init__(self):

        self.products = Products()

    def verify(self, product_id):

        response = self.products.get(product_id)

        product = response.get("data", {})

        images = product.get("images", [])

        print(f"{len(images)} images found.")

        return len(images) > 0