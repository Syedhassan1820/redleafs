from retail.api import API


class Categories(API):

    ENDPOINT = "product_categories"

    def all(self):

        return self.get(self.ENDPOINT)

    def get(self, category_id):

        return super().get(
            f"{self.ENDPOINT}/{category_id}"
        )