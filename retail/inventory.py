from retail.api import API


class Inventory(API):

    def update(
        self,
        product_id,
        payload
    ):

        return self.put(
            f"products/{product_id}",
            payload
        )