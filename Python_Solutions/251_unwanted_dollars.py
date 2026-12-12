def money_value(s):
    allowed_symbols = "-.0123456789"
    result = "".join(symbol for symbol in s if symbol in allowed_symbols)

    try:
        money = float(result)
        return money
    except ValueError:
        return 0.0


# print(money_value("12.34"))
# print(money_value(" $5.67"))
# print(money_value("-0.89"))
# print(money_value("-$ 0.1"))
# print(money_value("$-2.3456"))
# print(money_value("007"))
# print(money_value(" $ 89"))
# print(money_value("   .11"))
# print(money_value("$.2"))
# print(money_value("-.34"))
# print(money_value("$$$"))
