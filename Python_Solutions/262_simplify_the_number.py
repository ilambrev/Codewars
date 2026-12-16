def simplify(number):
    number_str = str(number)
    power = len(str(number)) - 1
    result = []

    while power >= 0:
        digit = int(number_str[-power - 1])

        if digit > 0:
            result.append(f"{digit}*{10 ** power}" if power > 1 else f"{digit}")

        power -= 1

    return "+".join(result)


# print(simplify(8964631))
# print(simplify(56))
# print(simplify(999))
# print(simplify(11))
# print(simplify(991))
# print(simplify(47))
# print(simplify(234))
# print(simplify(196587))
# print(simplify(660))
# print(simplify(600))
# print(simplify(9090))
# print(simplify(10104))
# print(simplify(80008))
# print(simplify(90000))
# print(simplify(0))
