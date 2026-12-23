def fold_array(array, runs):
    for _ in range(runs):
        temp = []

        middle = len(array) // 2

        for i in range(middle):
            temp.append(array[i] + array[-i-1])

        if len(array) % 2 != 0:
            temp.append(array[middle])

        array = temp

    return array


# print(fold_array([1, 2, 3, 4, 5], 1))
# print(fold_array([1, 2, 3, 4, 5], 2))
# print(fold_array([1, 2, 3, 4, 5], 3))
# print(fold_array([-9, 9, -8, 8, 66, 23], 1))
