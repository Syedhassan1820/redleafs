from lightspeed_api import LightspeedAPI

api = LightspeedAPI()

variant_id = "9b4a255d-3b71-4582-930b-f416a8b6791d"

response = api.get_product(variant_id)

print(response)