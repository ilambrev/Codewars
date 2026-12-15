from string import ascii_letters


def swap(s, n):
    n_binary = f"{n:b}"
    swapped_s = []
    i = 0

    for symbol in s:
        current_symbol = symbol

        if n_binary[i % len(n_binary)] == "1":
            current_symbol = current_symbol.swapcase()

        swapped_s.append(current_symbol)

        if current_symbol in ascii_letters:
            i += 1

    return "".join(swapped_s)


# print(swap("Hello world!", 11))
# print(swap("the quick broWn fox leapt over the fence", 9))
# print(swap("eVerybody likes ice cReam", 85))
# print(swap("gOOd MOrniNg", 7864))
# print(swap("how are you today?", 12345))
# print(swap("the lord of the rings", 0))
# print(swap("", 11345))
