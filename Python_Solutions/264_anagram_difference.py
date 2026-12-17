from collections import Counter


def anagram_difference(w1, w2):
    w1_letters = Counter(w1)
    w2_letters = Counter(w2)

    anagram_letters_count = 0

    for k, v in w1_letters.items():
        if k in w2_letters:
            anagram_letters_count += min(w1_letters[k], w2_letters[k])

    return len(w1) + len(w2) - 2 * anagram_letters_count


# print(anagram_difference("", ""))
# print(anagram_difference("a", ""))
# print(anagram_difference("", "a"))
# print(anagram_difference("ab", "a"))
# print(anagram_difference("ab", "ba"))
# print(anagram_difference("ab", "cd"))
# print(anagram_difference("codewars", "hackerrank"))
