from itertools import product


class VariantBuilder:

    def build(self, attributes, price, sku_prefix):

        attribute_names = list(attributes.keys())

        attribute_values = [
            attributes[name]["values"]
            for name in attribute_names
        ]

        variants = []

        for combo in product(*attribute_values):

            sku = []

            variant_definitions = []

            meta = {}

            for i, value in enumerate(combo):

                attribute = attributes[attribute_names[i]]

                sku.append(value[:3].upper())

                variant_definitions.append({

                    "attribute_id": attribute["id"],

                    "value": value

                })

                meta[attribute_names[i]] = value

            variants.append({

                "sku": f"{sku_prefix}-{'-'.join(sku)}",

                "price_excluding_tax": price,

                "variant_definitions": variant_definitions,

                "meta": meta

            })

        return variants