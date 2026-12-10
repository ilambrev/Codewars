from string import ascii_lowercase, ascii_uppercase


def shift(symbol, key):
    if symbol in ascii_lowercase:
        symbol = ascii_lowercase[(ascii_lowercase.find(symbol) + key) % 26]
    elif symbol in ascii_uppercase:
        symbol = ascii_uppercase[(ascii_uppercase.find(symbol) + key) % 26]

    return symbol


def encryptor(key, message):
    return "".join(shift(symbol, key) for symbol in message)


# print(encryptor(13, ""))
# print(encryptor(13, "Caesar Cipher"))
# print(encryptor(-5, "Hello World!"))
# print(encryptor(27, "Whoopi Goldberg"))
