
import requests
from pprint import pprint


def get_value(name):
    value = 0
    if name.rfind("2x16") != -1:
        value = 32
    elif name.rfind("2x8") != -1:
        value = 16
    elif name.rfind("2x4") != -1:
        value = 8
    elif name.rfind("2x32") != -1:
        value = 64
    elif name.rfind("32") != -1:
        value = 32
    elif name.rfind("64") != -1:
        value = 64
    elif name.rfind("16") != -1:
        value = 16
    elif name.rfind("8") != -1:
        value = 8
    elif name.rfind("4") != -1:
        value = 4
    elif name.rfind("128") != -1:
        value = 128
    return value


max4 = 1e9
id4 = -1


def set_max_and_id(value, amount, ID):
    global max4, id4
    current = 1000.0 / value * amount

    if value != 0:
        if max4 > current:
            id4 = ID
            max4 = current

    return True


print("Загрузка данных началась!")

for page in range(1, 1000):
    try:
        params = {
            "group": 0,
            "group_limit": 800,
            "limit": 50,
            "page": page
        }

        resp = requests.get(
            'https://catalog.onliner.by/sdapi/catalog.api/search/dram',
            params
        )

        data = resp.json()

        for product in data["products"]:
            ID = product["id"]
            FULL_NAME = product["full_name"]
            amount = float(product["prices"]["price_min"]["amount"])

            if FULL_NAME.rfind("DDR4") != -1:
                value = float(get_value(FULL_NAME))

                pprint(f"{ID}: {amount} : {value}")

                set_max_and_id(value, amount, ID)

    except Exception as e:
        print("Загрузка данных закончена!")
        break


print(f"ДДР4: {id4} : {max4} BYN")
