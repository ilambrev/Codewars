def rankings(arr):
    sorted_arr = sorted(arr, reverse=True)

    return [sorted_arr.index(el) + 1 for el in arr]


# print(rankings([1, 3, 2]))
# print(rankings([1, 2, 3, 4, 5]))
# print(rankings([3, 4, 1, 2, 5]))
# print(rankings([10, 20, 40, 50, 30]))
# print(rankings([1, 10]))
# print(rankings([22, 33, 18, 9, 110, 4, 1, 88, 6, 50]))
