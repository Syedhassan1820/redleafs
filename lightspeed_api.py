import requests
from config import BASE_URL, HEADERS


class LightspeedAPI:

    def __init__(self):
        self.base_url = BASE_URL
        self.headers = HEADERS

    def get(self, endpoint):

        url = f"{self.base_url}/{endpoint}"

        response = requests.get(
            url,
            headers=self.headers
        )

        print("Status :", response.status_code)

        try:
            return response.json()
        except:
            return response.text

    def get_product(self, product_id):

        return self.get(f"products/{product_id}")

    def post(self, endpoint, payload):

        url = f"{self.base_url}/{endpoint}"

        response = requests.post(
            url,
            headers=self.headers,
            json=payload
        )

        print("Status :", response.status_code)

        try:
            return response.json()
        except:
            return response.text

    def put(self, endpoint, payload):

        url = f"{self.base_url}/{endpoint}"

        response = requests.put(
            url,
            headers=self.headers,
            json=payload
        )

        print("Status :", response.status_code)

        try:
            return response.json()
        except:
            return response.text

    def delete(self, endpoint):

        url = f"{self.base_url}/{endpoint}"

        response = requests.delete(
            url,
            headers=self.headers
        )

        print("Status :", response.status_code)

        return response.status_code

    def create_variant_family(self, payload):

        url = f"{self.base_url}/product_families"

        response = requests.post(
            url,
            headers=self.headers,
            json=payload
        )

        print("Status :", response.status_code)

        try:
            return response.json()
        except:
            return response.text

    def get_product(self, product_id):
        return self.get(f"products/{product_id}")