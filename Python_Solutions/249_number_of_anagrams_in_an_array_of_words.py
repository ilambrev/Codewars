from collections import Counter


def anagram_counter(words):
    return sum(int(v * (v - 1) / 2) for v in Counter("".join(sorted(letter for letter in word)) for word in words).values() if v > 1)


# print(anagram_counter([]))
# print(anagram_counter(["dell", "ledl", "abc", "cba"]))
# print(anagram_counter(["dell", "ledl", "lled", "cba"]))
# print(anagram_counter(["dell", "ledl", "abc", "cba", "bca", "bac", "cab"]))
