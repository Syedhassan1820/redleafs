import requests

from config import BASE_URL
from config import APPLICATION_TOKEN


class API:

    def __init__(self):

        self.base_url = BASE_URL

        self.headers = {
            "Authorization": f"Bearer {APPLICATION_TOKEN}",
            "Content-Type": "application/json"
        }

    def get(self, endpoint, params=None):

        response = requests.get(
            f"{self.base_url}/{endpoint}",
            headers=self.headers,
            params=params
        )

        self._print_response(
            "GET",
            endpoint,
            response
        )

        return self._response(response)

    def post(self, endpoint, payload):

        response = requests.post(
            f"{self.base_url}/{endpoint}",
            headers=self.headers,
            json=payload
        )

        self._print_response(
            "POST",
            endpoint,
            response,
            payload
        )

        return self._response(response)

    def put(self, endpoint, payload):

        response = requests.put(
            f"{self.base_url}/{endpoint}",
            headers=self.headers,
            json=payload
        )

        self._print_response(
            "PUT",
            endpoint,
            response,
            payload
        )

        return self._response(response)

    def delete(self, endpoint):

        response = requests.delete(
            f"{self.base_url}/{endpoint}",
            headers=self.headers
        )

        self._print_response(
            "DELETE",
            endpoint,
            response
        )

        return self._response(response)

    def upload(self, endpoint, file_path):

        with open(file_path, "rb") as image:

            response = requests.post(
                f"{self.base_url}/{endpoint}",
                headers={
                    "Authorization": f"Bearer {APPLICATION_TOKEN}"
                },
                files={
                    "image": image
                }
            )

        self._print_response(
            "UPLOAD",
            endpoint,
            response
        )

        return self._response(response)

    @staticmethod
    def _response(response):

        try:
            return response.json()
        except Exception:
            return response.text

    @staticmethod
    def _print_response(
        method,
        endpoint,
        response,
        payload=None
    ):

        print("\n" + "=" * 70)

        print(f"{method} {endpoint}")

        if payload:

            import json

            print("\nPayload:")

            print(
                json.dumps(
                    payload,
                    indent=4
                )
            )

        print("\nStatus:", response.status_code)

        print(response.text)

        print("=" * 70)