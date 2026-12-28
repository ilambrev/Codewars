def char_check(text, mx, spaces):
    result = text
    
    if not spaces:
        result = result.replace(" ", "")

    if len(result) <= mx:
        return [True, result]
    else:
        return [False, result[:mx]]


# print(char_check("I am applying for the role of Base Manager on Titan.", 60, True))
# print(char_check("I am looking to relocate to the vicinity of Saturn for family reasons.", 70, True))
# print(char_check("As Deputy Base Manager on Phobos for five Martian years, I have significant relevant experience.", 90, False))
# print(char_check("A challenging career moment came with the rapid depletion of water supplies on Phobos.", 80, False))
# print(char_check("Despite what some have suggested, this had nothing to do with the decorative fountains I had installed in my private quarters.", 100, False))
# print(char_check("Anyway what sort of society would we be if a Deputy Base Manager couldn't allow herself a few luxuries?", 70, False))
# print(char_check("I swiftly resolved the situation with base-wide water rationing.", 60, True))
# print(char_check("After four Martian weeks of not washing, several colonists complained of the smell.", 80, True))
# print(char_check("But, as I pointed out, anyone complaining about standing downwind was lying. There was no wind.", 75, True))
# print(char_check("I have no notice period on Phobos. I can start immediately.", 50, True))
