def list_to_dictionary(lst):
    dict = {}

    for el in lst:
        dict[el] = dict.get(el, 0) + 1

    return dict


def arrays_similar(seq1, seq2):
    if len(seq1) != len(seq2):
        return False

    seq1_dict = list_to_dictionary(seq1)
    seq2_dict = list_to_dictionary(seq2)

    for key, value in seq1_dict.items():
        if key not in seq2_dict or value != seq2_dict[key]:
            return False

    return True


# print(arrays_similar([1, 2, 2, 3, 4], [2, 1, 2, 4, 3]))
# print(arrays_similar([2, 1, 2, 4, 3], [1, 2, 2, 3, 4]))
# print(arrays_similar(["1", 1], [1, "1"]))
# print(arrays_similar([2, 1, 2, 4, 3], [1, 1, 2]))
# print(arrays_similar([1, 1, 2], [4, 3, 2, 1, 1]))
# print(arrays_similar([1, 2, 2, 3], [3, 3, 2, 1]))
# print(arrays_similar([1, 2], ["1", 2]))
# print(arrays_similar(["1", 1], [1, 1]))
