def first_dup(s):
    for letter in s:
        if s.count(letter) > 1:
            return letter

    return None


# print(first_dup("tweet"))
# print(first_dup("Ode to Joy"))
# print(first_dup("ode to joy"))
# print(first_dup("bar"))
# print(first_dup("123123"))
# print(first_dup("!@#$!@#$"))
# print(first_dup("1a2b3a3c"))
