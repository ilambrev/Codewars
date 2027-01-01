def first_n_smallest(arr, n):
    sorted_arr = sorted(arr)
    n_smallest = sorted_arr[:n]
    n_smallest_ordered = []

    for num in arr:
        if num in n_smallest:
            n_smallest_ordered.append(num)
            n_smallest.remove(num)
        if len(n_smallest_ordered) == n:
            break

    return n_smallest_ordered


# print(first_n_smallest([1, 2, 3, 4, 5], 3))
# print(first_n_smallest([5, 4, 3, 2, 1], 3))
# print(first_n_smallest([1, 2, 3, 1, 2], 3))
# print(first_n_smallest([1, 2, 3, -4, 0], 3))
# print(first_n_smallest([1, 2, 3, 4, 5], 0))
# print(first_n_smallest([1, 2, 3, 4, 5], 5))
# print(first_n_smallest([1, 2, 3, 4, 2], 4))
# print(first_n_smallest([2, 1, 2, 3, 4, 2], 2))
# print(first_n_smallest([2, 1, 2, 3, 4, 2], 3))
# print(first_n_smallest([2, 1, 2, 3, 4, 2], 4))
