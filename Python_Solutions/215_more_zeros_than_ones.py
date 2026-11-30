def more_zeros(s):
    chars = []

    for ch in s:
        ascii_code = ord(ch)
        binary_representation = format(ascii_code, "b")

        if ch not in chars and binary_representation.count("0") > len(binary_representation) / 2:
            chars.append(ch)

    return chars


# print(more_zeros("abcde"))
# print(more_zeros("thequickbrownfoxjumpsoverthelazydog"))
# print(more_zeros("THEQUICKBROWNFOXJUMPSOVERTHELAZYDOG"))
# print(more_zeros("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890_"))
# print(more_zeros("abcdabcd"))
# print(more_zeros("Forgiveness is the fragrance that the violet sheds on the heal that has crushed it"))
