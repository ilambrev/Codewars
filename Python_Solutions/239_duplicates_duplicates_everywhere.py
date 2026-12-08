def remove_duplicate_ids(obj):
    chars = set()
    obj = {k: v for k, v in sorted(obj.items(), key=lambda c: int(c[0]))}

    for key, value in list(obj.items())[::-1]:
        key_chars = []

        for char in value:
            if char not in chars:
                chars.add(char)
                key_chars.append(char)

        obj[key] = key_chars

    return obj


# a = {
#     "1": ["A", "B", "C"],
#     "2": ["A", "B", "D", "A"]
# }
# res_a = {
#     "1": ["C"],
#     "2": ["A", "B", "D"]
# }
# print(remove_duplicate_ids(a))

# b = {
#     "1": ["C", "F", "G"],
#     "2": ["A", "B", "C"],
#     "3": ["A", "B", "D"]
# }
# res_b = {
#     "1": ["F", "G"],
#     "2": ["C"],
#     "3": ["A", "B", "D"]
# }
# print(remove_duplicate_ids(b))

# c = {
#     "1": ["A"],
#     "2": ["A"],
#     "3": ["A"]
# }
# res_c = {
#     "1": [],
#     "2": [],
#     "3": ["A"]
# }
# print(remove_duplicate_ids(c))

# d = {
#     "432": ["A", "A", "B", "D"],
#     "53": ["L", "G", "B", "C"],
#     "236": ["L", "A", "X", "G", "H", "X"],
#     "11": ["P", "R", "S", "D"]
# }
# res_d = {
#     "11": ["P", "R", "S"],
#     "53": ["C"],
#     "236": ["L", "X", "G", "H"],
#     "432": ["A", "B", "D"]
# }
# print(remove_duplicate_ids(d))
