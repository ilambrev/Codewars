def pair_of_shoes(shoes):
    pairs = {}

    for shoe in shoes:
        pairs.setdefault(shoe[1], [0, 0])[shoe[0]] += 1

    return sum(1 for v in pairs.values() if v[0] != v[1]) == 0


# print(pair_of_shoes([[0, 21], [1, 23], [1, 21], [0, 23]]))
# print(pair_of_shoes([[0, 21], [1, 23], [1, 21], [1, 23]]))
# print(pair_of_shoes([[0, 23], [1, 21], [1, 23], [0, 21], [1, 22], [0, 22]]))
# print(pair_of_shoes([[0, 23], [1, 21], [1, 23], [0, 21]]))
# print(pair_of_shoes([[0, 23], [1, 21], [1, 22], [0, 21]]))
# print(pair_of_shoes([[0, 23]]))
# print(pair_of_shoes([[0, 23], [1, 23]]))
# print(pair_of_shoes([[0, 23], [1, 23], [1, 23], [0, 23]]))
# print(pair_of_shoes([[0, 23], [1, 22]]))
# print(pair_of_shoes([[0, 23], [1, 23], [1, 23], [0, 23], [0, 23], [0, 23]]))
