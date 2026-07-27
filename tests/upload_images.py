from image_uploader import ImageUploader

PRODUCT_IDS = [
    "576a99b2-68fb-44a7-93ed-3181db2ff878"
]

uploader = ImageUploader()

print("Starting upload...")

for product_id in PRODUCT_IDS:

    print(f"Uploading image for {product_id}")

    response = uploader.upload(
        product_id,
        "images/black.jpg"
    )

    print("Response:")
    print(response)

print("Finished.")