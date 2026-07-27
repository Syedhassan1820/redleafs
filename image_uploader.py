import os
import requests

from config import BASE_URL, HEADERS


class ImageUploader:

    def upload(self, product_id, image_path):

        url = f"{BASE_URL}/products/{product_id}/actions/image_upload"

        headers = {
            "Authorization": HEADERS["Authorization"],
            "Accept": "application/json"
        }

        with open(image_path, "rb") as image:

            files = {
                "image": image
            }

            response = requests.post(
                url,
                headers=headers,
                files=files
            )

        print("Status :", response.status_code)

        if response.text:
            print(response.text)

        try:
            return response.json()
        except Exception:
            return response.text