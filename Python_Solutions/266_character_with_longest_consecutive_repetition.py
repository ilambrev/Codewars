import re


def longest_repetition(chars):
    if chars:
        longest = sorted((r.group(0) for r in re.finditer(r"(.)\1*", chars)), key=lambda r: len(r), reverse=True)[0]
        return (longest[0], len(longest))

    return ("", 0)


# print(longest_repetition("aaaabb"))
# print(longest_repetition("bbbaaabaaaa"))
# print(longest_repetition("cbdeuuu900"))
# print(longest_repetition("abbbbb"))
# print(longest_repetition("aabb"))
# print(longest_repetition("ba"))
# print(longest_repetition(""))
