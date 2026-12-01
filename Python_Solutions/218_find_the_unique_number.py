from collections import Counter


def find_unique(numbers):
    return next((k for k, v in Counter(numbers).items() if v == 1), None)


# print(find_unique([1, 8, 4, 4, 6, 1, 8]))
# print(find_unique([517540064, 517540064, 2110375128]))
# print(find_unique([1268909776, 1479009547, 1268909776, 1479009547, 8752444]))
# print(find_unique(list(range(1, 1_000_000))*2 + [1234567]))
