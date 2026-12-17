def sort_array(a):
    odds_sorted = sorted(num for num in a if num % 2 != 0)
    evens_sorted = sorted((num for num in a if num % 2 == 0), reverse=True)
    index_odds = 0
    index_evens = 0

    for i, num in enumerate(a):
        if num % 2 == 0:
            a[i] = evens_sorted[index_evens]
            index_evens += 1
        else:
            a[i] = odds_sorted[index_odds]
            index_odds += 1

    return a


# print(sort_array([5, 3, 2, 8, 1, 4, 11]))
# print(sort_array([2, 22, 37, 11, 4, 1, 5, 0]))
# print(sort_array([1, 111, 11, 11, 2, 1, 5, 0]))
# print(sort_array([]))
