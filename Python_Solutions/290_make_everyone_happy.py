def smile(text):
    faces = {
        ":(": ":)",
        ";(": ";)",
        "=(": "=)",
        ":[": ":]",
        ";[": ";]",
        "=[": "=]",
        ":-(": ":-)",
        ";-(": ";-)",
        "=-(": "=-)",
        ":-[": ":-]",
        ";-[": ";-]",
        "=-[": "=-]",
        ":~(": ":~)",
        ";~(": ";~)",
        "=~(": "=~)",
        ":~[": ":~]",
        ";~[": ";~]",
        "=~[": "=~]"
    }

    for sad_face, funny_face in faces.items():
        text = text.replace(sad_face, funny_face)

    return text


# print(smile('Howdy :('))
# print(smile('Never be sad =['))
# print(smile('It\'s been raining all day ;-('))
# print(smile('My friend got married ;~['))
# print(smile('Change this `=(` and this `:[`'))
# print(smile('Funny smileys: ;~[ :( :-( :~[ :-['))
# print(smile('The list of positive numbers is [1,2,3,4...]'))
# print(smile('(((-)(((-)))(-)))'))
