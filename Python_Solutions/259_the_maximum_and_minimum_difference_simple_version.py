def max_and_min(arr1, arr2):
    max_value = max(abs(max(arr1) - min(arr2)), abs(max(arr2) - min(arr1)))
    min_value = max_value

    for num1 in arr1:
        for num2 in arr2:
            diff = abs(num1 - num2)

            if diff < min_value:
                min_value = diff

    return [max_value, min_value]


# print(max_and_min([3, 10, 5], [20, 7, 15, 8]))
# print(max_and_min([3], [20]))
# print(max_and_min([3, 10, 5], [3, 10, 5]))
# print(max_and_min([1, 2, 3, 4, 5], [6, 7, 8, 9, 10]))
