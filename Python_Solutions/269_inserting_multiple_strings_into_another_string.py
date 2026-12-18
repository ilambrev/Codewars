def insert_at_indexes(phrase, word, indexes):
    for count, i in enumerate(indexes):
        new_i = i + len(word) * count
        phrase = phrase[:new_i] + word + phrase[new_i:]
    
    return phrase


# print(insert_at_indexes("I like codewars! It makes me happy.", " really", [1, 28]))
# print(insert_at_indexes("I really like codewars! It makes me really happy.", "'d", [1, 26]))
# print(insert_at_indexes("'I' write a wi said Phi", "ll", [3, 14, 24]))
