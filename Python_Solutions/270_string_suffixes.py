def score_suffix(str_, suffix):
    score = 0

    for i in range(len(suffix), 0, -1):
        sub_suffix = suffix[:i]

        if str_.startswith(sub_suffix):
            score += len(sub_suffix)
            break

    return score


def string_suffix(str_):
    return sum(score_suffix(str_, str_[i:]) for i in range(len(str_)))


# print(string_suffix("aa"))
# print(string_suffix("abc"))
# print(string_suffix("ababaa"))
# print(string_suffix("aaaa"))
# print(string_suffix("aaaaa"))
# print(string_suffix("aaaaaa"))
# print(string_suffix("mnsomn"))
# print(string_suffix("apple"))
# print(string_suffix("a"))
# print(string_suffix("pippi"))
