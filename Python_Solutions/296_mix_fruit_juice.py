def mix_fruit(arr):
    regular_fruits = {
        "banana": 5,
        "orange": 5,
        "apple": 5,
        "lemon": 5,
        "grapes": 5
    }
    special_fruits = {
        "avocado": 7,
        "strawberry": 7,
        "mango": 7
    }
    extra_special_fruits_cost = 9
    total_price = 0

    for fruit in arr:
        fruit_lowercase = fruit.lower()
        if fruit_lowercase in regular_fruits:
            total_price += regular_fruits[fruit_lowercase]
        elif fruit_lowercase in special_fruits:
            total_price += special_fruits[fruit_lowercase]
        else:
            total_price += extra_special_fruits_cost

    return round(total_price / len(arr))


# print(mix_fruit(["banana", "mango", "avocado"]))
# print(mix_fruit(["melon", "Mango", "kiwi"]))
# print(mix_fruit(["watermelon", "cherry", "avocado"]))
# print(mix_fruit(["watermelon", "lime", "tomato"]))
# print(mix_fruit(["blackBerry", "coconut", "avocado"]))
# print(mix_fruit(["waterMelon", "mango"]))
# print(mix_fruit(["watermelon", "pEach"]))
# print(mix_fruit(["watermelon", "Orange", "grapes"]))
# print(mix_fruit(["watermelon"]))
# print(mix_fruit(["BlACKbeRrY", "cOcONuT", "avoCaDo"]))
