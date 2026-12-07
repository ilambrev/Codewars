def is_prime(num):
    if num < 2:
        return False

    for i in range(2, (num // 2) + 1):
        if num % i == 0:
            return False

    return True


def total(arr):
    return sum(arr[i] for i in range(len(arr)) if is_prime(i))


# print(total([]))
# print(total([1, 2, 3, 4]))
# print(total([1, 2, 3, 4, 5, 6]))
# print(total([1, 2, 3, 4, 5, 6, 7, 8]))
# print(total([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]))
# print(total([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]))
# print(total([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]))
