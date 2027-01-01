def shorten(strng, length, glue="..."):
    if len(strng) <= length:
        return strng

    if len(glue) > length - 2:
        return strng[:length]

    half_index = len(strng) // 2
    shring_length = len(strng) - length + len(glue)
    first_shring_half = shring_length // 2
    second_shring_half = shring_length - first_shring_half
    first_half = strng[0:half_index-first_shring_half]
    second_half = strng[half_index+second_shring_half:]

    return f"{first_half}{glue}{second_half}"


# print(shorten("The quick brown fox jumps over the lazy dog", 27))
# print(shorten("The quick brown fox jumps over the lazy dog", 27, "----"))
