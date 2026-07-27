from retail.api import API
from retail.constants import PRODUCTS
from retail.constants import IMAGE_UPLOAD


class Images(API):

    def upload(

        self,

        product_id,

        image_path

    ):

        endpoint = (

            f"{PRODUCTS}/"

            f"{product_id}/"

            f"{IMAGE_UPLOAD}"

        )

        return super().upload(

            endpoint,

            image_path

        )