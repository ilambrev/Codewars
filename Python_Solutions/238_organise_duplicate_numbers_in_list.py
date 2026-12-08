from collections import Counter


def group(arr):
    nums_repeats = Counter(arr)
    result = []

    for num in arr:
        if nums_repeats[num] > 0:
            result.append([num] * nums_repeats[num])
            nums_repeats[num] = 0

    return result


# print(group([3, 2, 6, 2, 1, 3]))
# print(group([3, 2, 6, 2]))
# print(group([]))
# print(group([1, 100, 4, 2, 4]))
# print(group([-1, 1, -1]))
