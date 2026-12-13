def minimum_sum(values, n):
    return sum(sorted(values)[:n])


def maximum_sum(values, n):
    return sum(sorted(values, reverse=True)[:n])


# print(minimum_sum([5, 4, 3, 2, 1], 2))
# print(maximum_sum([5, 4, 3, 2, 1], 3))
