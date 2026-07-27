from retail.api import API

from builders.variant_builder import VariantBuilder
from builders.product_builder import ProductBuilder

from models.product_data import PRODUCT


class VariantFamily:

    def __init__(self):

        self.api = API()

    def create(self):

        payload = ProductBuilder().build()

        response = self.api.post(
            "products",
            payload
        )

        return response