def amount_of_pages(summary):
    pages = 0
    digits = 0

    while digits < summary:
        pages += 1
        if pages >= 100000:
            digits += 6
        elif pages >= 10000:
            digits += 5
        elif pages >= 1000:
            digits += 4
        elif pages >= 100:
            digits += 3
        elif pages >= 10:
            digits += 2
        else:
            digits += 1

    return pages


# print(amount_of_pages(5))
# print(amount_of_pages(25))
# print(amount_of_pages(1095))
# print(amount_of_pages(185))
# print(amount_of_pages(660))
