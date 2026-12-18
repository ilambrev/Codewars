def loneliest(strng):
    strng_strip = strng.strip()
    letters = []

    for i, symbol in enumerate(strng_strip):
        if symbol != " ":
            index = i - 1
            counter = 0

            while index >= 0:
                if strng_strip[index] == " ":
                    counter += 1
                    index -= 1
                else:
                    break

            index = i + 1

            while index < len(strng_strip):
                if strng_strip[index] == " ":
                    counter += 1
                    index += 1
                else:
                    break

            letters.append([symbol, counter])

    max_value = max(letter[1] for letter in letters)

    return [letter[0] for letter in letters if letter[1] == max_value]


# print(sorted(loneliest("a")))
# print(sorted(loneliest("abc d   ef  g   h i j      ")))
# print(sorted(loneliest("a   b   c ")))
# print(sorted(loneliest("  abc  d  z    f gk s ")))
# print(sorted(loneliest("a  b  c  de  ")))
# print(sorted(loneliest("abc")))
