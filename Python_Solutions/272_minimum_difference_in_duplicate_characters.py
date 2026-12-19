def min_repeating_character_difference(text):
    searched_character = ""
    min_diff = len(text)

    for i in range(len(text) - 1):
        character = text[i]
        next_repeat_index = text.find(character, i+1)

        if next_repeat_index > -1:
            diff = next_repeat_index - i

            if diff < min_diff:
                searched_character = character
                min_diff = diff

    return (min_diff, searched_character) if searched_character else None


# print(min_repeating_character_difference("aabbca"))
# print(min_repeating_character_difference("abded"))
# print(min_repeating_character_difference("abbbbbc"))
# print(min_repeating_character_difference("aa"))
# print(min_repeating_character_difference("aba"))
# print(min_repeating_character_difference("asdfghjk"))
# print(min_repeating_character_difference("abcde"))
# print(min_repeating_character_difference("qwertyuiopasdfghjklcvbn"))
