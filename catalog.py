from lightspeed_api import LightspeedAPI


class Catalog:

    def __init__(self):

        self.api = LightspeedAPI()

    def create_family(self):

        payload = {

            "name": "Nike Team Jersey",

            "classification": "VARIANT",

            "variant_attribute_ids": [

                "891df828-3c20-4a1f-9bca-4279e1d623ef",  # Color

                "439e7736-2efb-40ce-9c2c-283a5e435ca5"   # Size

            ],

            "products": [

                {
                    "variant_attributes": [

                        "Black",

                        "S"

                    ],

                    "codes": [

                        {
                            "type": "CUSTOM",

                            "code": "NJ-BLK-S"
                        }

                    ]
                },

                {
                    "variant_attributes": [

                        "Black",

                        "M"

                    ],

                    "codes": [

                        {
                            "type": "CUSTOM",

                            "code": "NJ-BLK-M"
                        }

                    ]
                },

                {
                    "variant_attributes": [

                        "Blue",

                        "S"

                    ],

                    "codes": [

                        {
                            "type": "CUSTOM",

                            "code": "NJ-BLU-S"
                        }

                    ]
                },

                {
                    "variant_attributes": [

                        "Blue",

                        "M"

                    ],

                    "codes": [

                        {
                            "type": "CUSTOM",

                            "code": "NJ-BLU-M"
                        }

                    ]
                }

            ]

        }

        return self.api.create_variant_family(payload)