def sum_arrays(array1, array2):
    if not array1 and not array2:
        return []

    first_num = int("".join(str(num) for num in array1)) if array1 else 0
    second_num = int("".join(str(num) for num in array2)) if array2 else 0
    nums_sum = first_num + second_num
    result = [int(digit) for digit in str(abs(nums_sum))]

    if nums_sum < 0:
        result[0] = -result[0]

    return result


# print(sum_arrays([3, 2, 9], [1, 2]))
# print(sum_arrays([4, 7, 3], [1, 2, 3]))
# print(sum_arrays([1], [5, 7, 6]))
# print(sum_arrays([-3, 4, 2], [3, 4, 4]))
# print(sum_arrays([], []))
# print(sum_arrays([0], []))
# print(sum_arrays([], [1, 2]))
