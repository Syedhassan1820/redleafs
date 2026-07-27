from retail.api import API


class Variants(API):

    ENDPOINT = "products"

    def get(self, variant_id):

        return super().get(
            f"{self.ENDPOINT}/{variant_id}"
        )

    def update(
        self,
        variant_id,
        payload
    ):

        return self.put(
            f"{self.ENDPOINT}/{variant_id}",
            payload
        )