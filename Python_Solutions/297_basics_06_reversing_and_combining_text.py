def reverse_and_combine_text(text):
    words = text.split()
    temp_words = []

    while len(words) != 1:
        words = [word[::-1] for word in words]

        for i in range(0, len(words), 2):
            temp_words.append("".join(words[i:i+2]))

        words = [word for word in temp_words]
        temp_words.clear()

    return words[0]


# print(reverse_and_combine_text("abc def"))
# print(reverse_and_combine_text("abc def ghi jkl"))
# print(reverse_and_combine_text("dfghrtcbafed"))
# print(reverse_and_combine_text("234hh54 53455 sdfqwzrt rtteetrt hjhjh lllll12  44"))
# print(reverse_and_combine_text("sdfsdf wee sdffg 342234 ftt"))
