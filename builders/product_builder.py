from builders.variant_builder import VariantBuilder


class ProductBuilder:

    def __init__(self, product):

        self.product = product

    def build(self):

        variants = VariantBuilder().build(
            self.product["attributes"],
            self.product["price"],
            self.product["sku_prefix"]
        )

        return {

            "name": self.product["name"],

            "description": self.product["description"],

            "variants": variants

        }