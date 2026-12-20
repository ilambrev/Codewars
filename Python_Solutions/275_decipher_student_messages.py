from math import sqrt


def decipher_message(message):
    length = len(message)
    greed_side = int(sqrt(length))
    decoded_message = []

    for i in range(greed_side):
        for j in range(i, length, greed_side):
            decoded_message.append(message[j])

    return "".join(decoded_message)


# print(decipher_message("ArNran u rstm5twob  e ePb"))
# print(decipher_message("ArNran u rstm8twob  e ePc"))
# print(decipher_message("7660yyyay59y9y85"))
# print(decipher_message(" 5y7622a067 8y62"))
