from images.image_map import IMAGE_MAP


class ImageBuilder:

    def build(self, variants):

        uploads = []
        uploaded_colors = set()

        for variant in variants:

            color = variant["meta"]["Color"]

            # Skip duplicate colors
            if color in uploaded_colors:
                continue

            uploaded_colors.add(color)

            # Skip if no image exists
            if color not in IMAGE_MAP:

                print(f"⚠ No image found for color: {color}")

                continue

            uploads.append({

                "color": color,

                "image": IMAGE_MAP[color]

            })

        return uploads