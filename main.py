# from publisher.publisher import Publisher
# from models.product_data import PRODUCT

# import json


# def main():

#     publisher = Publisher(PRODUCT)

#     response = publisher.publish()

#     print(json.dumps(response, indent=4))


# if __name__ == "__main__":
#     main()

from publisher.publisher import Publisher
from models.product_data import PRODUCT


def main():

    publisher = Publisher(PRODUCT)

    publisher.publish()


if __name__ == "__main__":
    main()