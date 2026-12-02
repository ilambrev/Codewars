import hashlib


def crack(hash):
    pin = 0
    pin_str = f"{pin:05d}"

    while hashlib.md5(pin_str.encode()).hexdigest() != hash:
        pin += 1
        pin_str = f"{pin:05d}"

    return pin_str


# print(crack("827ccb0eea8a706c4c34a16891f84e7b"))
# print(crack("86aa400b65433b608a9db30070ec60cd"))
