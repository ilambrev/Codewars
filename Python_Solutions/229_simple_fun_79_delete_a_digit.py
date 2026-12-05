def delete_digit(n):
    n_str = str(n)

    for i in range(1, len(n_str)):
        if int(n_str[i]) > int(n_str[i-1]):
            n_str = n_str[:i-1] + n_str[i:]
            break

        if i == len(n_str) - 1:
            n_str = n_str[:i]

    return int(n_str)


# print(delete_digit(152))
# print(delete_digit(1001))
# print(delete_digit(10))
