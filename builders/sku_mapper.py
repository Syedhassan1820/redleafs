class SKUMapper:

    def build(self, response):

        sku_map = {}

        for product in response["data"]:

            sku_map[product["sku"]] = product["id"]

        return sku_map