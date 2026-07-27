from lightspeed_api import LightspeedAPI


class Product:

    def __init__(self, name):

        self.api = LightspeedAPI()

        self.name = name
        self.description = ""
        self.price = 0
        self.cost = 0

        self.sku = ""
        self.barcode = ""

        self.brand = ""
        self.supplier = ""
        self.category = ""

        self.options = []

        self.images = []

        self.active = True

    def add_option(self, name, values):

        self.options.append({
            "name": name,
            "values": values
        })

    def add_images(self, folder):

        self.images.append(folder)

    def publish(self):
        payload = {
            "name": self.name,
            "description": self.description,
            "sku": self.sku,
            "price_excluding_tax": self.price,
            "supply_price": self.cost,
            "active": self.active
        }

        response = self.api.post("products", payload)

        # Product created
        if "data" in response:
            product_id = response["data"][0]

            print(f"\n✅ Product Created")
            print(product_id)

            return product_id

        # Product already exists
        if response.get("error") == "Validation Error":

            fields = response.get("fields", {})

            if "name_existing_id" in fields:

                product_id = fields["name_existing_id"]

                print("\n⚠ Product already exists")

                print("Using existing product:")

                print(product_id)

                return product_id

        print(response)

        return None