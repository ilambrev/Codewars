def validate_bet(game, text):
    valid_symbols = "0123456789, "

    if sum(1 for symbol in text if symbol not in valid_symbols) > 0:
        return None

    bet = sorted(int(num) for num in text.replace(",", " ").strip().split())

    if len(bet) != game[0] or bet[0] < 1 or bet[-1] > game[1] or len(set(bet)) != game[0]:
        return None

    return bet


# print(validate_bet([5, 90], "1 2 3 4 5"))
# print(validate_bet([5, 90], "5 , 3, 1  4,2"))
# print(validate_bet([5, 90], "1, 2, 3; 4, 5"))
# print(validate_bet([5, 90], "1, 2, 3, 4"))
# print(validate_bet([5, 90], "1, 2, 3, 4, 95"))
