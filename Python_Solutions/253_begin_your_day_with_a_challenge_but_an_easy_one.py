def one_two_three(n):
    whole_part = n // 9
    remainder = n % 9
    first_num = int("9" * (whole_part) + str(remainder)) if remainder > 0 else int("0" + "9" * (whole_part))
    second_num = int("1" * n if n > 0 else 0)

    return [first_num, second_num]


# print(one_two_three(0))
# print(one_two_three(1))
# print(one_two_three(2))
# print(one_two_three(3))
# print(one_two_three(19))
