def split_integer(num, parts):
    result = [num // parts] * parts
    reminder = num % parts
    start_index = parts - reminder

    for i in range(start_index, parts):
        result[i] += 1

    return result


# print(split_integer(10, 1))
# print(split_integer(2, 2))
# print(split_integer(20, 5))
# print(split_integer(20, 6))
# print(split_integer(11, 3))
# print(split_integer(4000, 37))
