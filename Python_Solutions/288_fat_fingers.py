def fat_fingers(st):
    result = []
    is_caps_lock_on = False

    for symbol in st:
        if symbol in "aA":
            is_caps_lock_on = not is_caps_lock_on
        elif is_caps_lock_on:
            result.append(symbol.swapcase())
        else:
            result.append(symbol)

    return "".join(result)


# print(fat_fingers("The quick brown fox jumps over the lazy dog."))
# print(fat_fingers("aAaaaaAaaaAAaAa"))
# print(fat_fingers("The end of the institution, maintenance, and administration of government, is to secure the existence of the body politic, to protect it, and to furnish the individuals who compose it with the power of enjoying in safety and tranquillity their natural rights, and the blessings of life: and whenever these great objects are not obtained, the people have a right to alter the government, and to take measures necessary for their safety, prosperity and happiness."))
# print(fat_fingers(""))
# print(fat_fingers("a99&a6/<a}"))
# print(fat_fingers("Freddy is pretty good with his fingers right now!"))
# print(fat_fingers("abABaBabAb"))
# print(fat_fingers("Important messaGe!"))
