import re


def licence_plate(s):
    symbols = "ABCDEFGHIJKLMNOPQRSTUVWXYZ-"
    numbers = "0123456789"

    plate = "".join(symbol if symbol in symbols or symbol in numbers else "-" for symbol in s.upper())
    plate = re.sub(r"\-+", "-", plate).strip("-")

    if not plate or len(plate) < 2 or plate.isnumeric():
        return "not possible"

    return re.sub(r"(?<=[A-Z])(?=\d)|(?<=\d)(?=[A-Z])", "-", plate)[:8].strip("-")


# print(licence_plate("mercedes"))
# print(licence_plate("anter69"))
# print(licence_plate("1st"))
# print(licence_plate("~c0d3w4rs~"))
# print(licence_plate("I'm cool!"))
# print(licence_plate("1337"))
