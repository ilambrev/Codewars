def solve(arr):
    return min(arr[0] + arr[1], arr[0] + arr[2], arr[1] + arr[2], sum(arr) // 2)


# print(solve([1, 1, 1]))
# print(solve([1, 2, 1]))
# print(solve([4, 1, 1]))
# print(solve([8, 2, 8]))
# print(solve([8, 1, 4]))
# print(solve([7, 4, 10]))
# print(solve([12, 12, 12]))
# print(solve([1, 23, 2]))
