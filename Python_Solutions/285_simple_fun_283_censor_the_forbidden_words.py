def censor_this(text, forbidden_words):
    return " ".join("*" * len(word) if word.lower() in forbidden_words else word for word in text.split())


# print(censor_this("The cat does not like the fire", ["cat", "fire"]))
# print(censor_this("The cat does not like the therapy", ["the", "like"]))
# print(censor_this("Javascript is the BEST programming language and LOLCODE is the Worst", ["worst", "best"]))
# print(censor_this("A bald eagle is a worthy adversary", ["bald", "a"]))
# print(censor_this("The MAGIC words are fiz buzz and plaf", []))
# print(censor_this("The MAGIC words are fiz buzz and plaf", ["fluzz", "z", "ping", "narf", "tedd", "troz", "zort"]))
