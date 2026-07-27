from lightspeed_api import LightspeedAPI


class VariantAttributes:

    def __init__(self):
        self.api = LightspeedAPI()

    def create(self, name):

        payload = {
            "name": name
        }

        response = self.api.post(
            "variant_attributes",
            payload
        )

        print(response)

        return response