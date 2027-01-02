def find_in_array(seq, predicate):
    return next((i for i, v in enumerate(seq) if predicate(v, i)), -1)


# def true_if_even(v, i): return v % 2 == 0
# def never_true(v, i): return False
# def true_if_value_equals_index(v, i): return v == i
# def true_if_length_equals_index(v, i): return len(v) == i


# print(find_in_array([], true_if_even))
# print(find_in_array([1, 3, 5, 6, 7], true_if_even))
# print(find_in_array([2, 4, 6, 8], true_if_even))
# print(find_in_array([2, 4, 6, 8], never_true))
# print(find_in_array([13, 5, 3, 1, 4, 5], true_if_value_equals_index))
# print(find_in_array(["one", "two", "three", "four", "five", "six"], true_if_length_equals_index))
# print(find_in_array(["bc", "af", "d", "e"], true_if_length_equals_index))
