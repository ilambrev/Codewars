def hamming_distance(a, b):
    a_binary = f"{a:020b}"
    b_binary = f"{b:020b}"

    return sum(1 for i in range(len(a_binary)) if a_binary[i] != b_binary[i])


# print(hamming_distance(25, 87))
# print(hamming_distance(256, 302))
# print(hamming_distance(543, 634))
# print(hamming_distance(34013, 702))
