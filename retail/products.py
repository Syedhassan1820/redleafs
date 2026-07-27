from retail.api import API


class Products(API):

    ENDPOINT = "products"

    def create(self, payload):
        return self.post(self.ENDPOINT, payload)

    def get(self, product_id):
        return super().get(f"{self.ENDPOINT}/{product_id}")

    def get_all(self, page=1, page_size=200):
        return super().get(
            f"{self.ENDPOINT}?page={page}&page_size={page_size}"
        )

    def update(self, product_id, payload):
        return self.put(
            f"{self.ENDPOINT}/{product_id}",
            payload
        )

    def delete(self, product_id):
        return super().delete(
            f"{self.ENDPOINT}/{product_id}"
        )