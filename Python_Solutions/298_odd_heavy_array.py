def is_odd_heavy(arr):
    odd_elements = []
    even_elements = []

    for element in arr:
        if element % 2 == 0:
            even_elements.append(element)
        else:
            odd_elements.append(element)

    if not odd_elements:
        return False

    if not even_elements:
        return True

    min_odd = min(odd_elements)
    max_even = max(even_elements)

    return min_odd > max_even


# print(is_odd_heavy([0, 2, 19, 4, 4]))
# print(is_odd_heavy([1, -2, -1, 2]))
# print(is_odd_heavy([-3, 2, 1, 3, -1, -2]))
# print(is_odd_heavy([3, 4, -2, -3, -2]))
# print(is_odd_heavy([-1, 1, -2, 2, -2, -2, -4, 4]))
# print(is_odd_heavy([-1, -2, 21]))
# print(is_odd_heavy([0, 0, 0, 0]))
# print(is_odd_heavy([0, -1, 1]))
# print(is_odd_heavy([0, 2, 3]))
# print(is_odd_heavy([0]))
# print(is_odd_heavy([]))
# print(is_odd_heavy([1]))
# print(is_odd_heavy([0, 1, 2, 3, 4, 0, -2, -1, -4, -3]))
# print(is_odd_heavy([1, -1, 3, -1]))
# print(is_odd_heavy([1, -1, 2, -2, 3, -3, 0]))
# print(is_odd_heavy([3]))
# print(is_odd_heavy([2, 4, 6]))
# print(is_odd_heavy([-2, -4, -6, -8, -11]))
