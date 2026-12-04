def numericals(s):
    symbols = {}
    result = []

    for symbol in s:
        symbols[symbol] = symbols.get(symbol, 0) + 1
        result.append(str(symbols[symbol]))

    return "".join(result)


# print(numericals("Hello, World!"))
# print(numericals("Hello, World! It's me, JomoPipi!"))
# print(numericals("hello hello"))
# print(numericals("Hello"))
# print(numericals("aaaaaaaaaaaa"))
