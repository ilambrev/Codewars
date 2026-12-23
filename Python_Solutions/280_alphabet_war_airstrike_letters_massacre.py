def explode_bombs(fight):
    surviving_symbols = list(fight)

    for i in range(len(surviving_symbols)):
        if surviving_symbols[i] == "*":
            surviving_symbols[i] = "_"

            if i > 0 and fight[i-1] != "*":
                surviving_symbols[i-1] = "_"

            if i < len(surviving_symbols) - 1 and fight[i+1] != "*":
                surviving_symbols[i+1] = "_"

    return "".join(symbol for symbol in surviving_symbols if symbol != "_")


def alphabet_war(fight):
    left_side_letters = {
        "w": 4,
        "p": 3,
        "b": 2,
        "s": 1
    }
    right_side_letters = {
        "m": 4,
        "q": 3,
        "d": 2,
        "z": 1
    }

    fight = explode_bombs(fight)
    left_points = 0
    right_points = 0

    for letter in fight:
        if letter in left_side_letters:
            left_points += left_side_letters[letter]

        if letter in right_side_letters:
            right_points += right_side_letters[letter]

    if left_points > right_points:
        return "Left side wins!"
    elif left_points < right_points:
        return "Right side wins!"
    else:
        return "Let's fight again!"


# print(alphabet_war("z"))
# print(alphabet_war("****"))
# print(alphabet_war("z*dq*mw*pb*s"))
# print(alphabet_war("zdqmwpbs"))
# print(alphabet_war("zz*zzs"))
# print(alphabet_war("sz**z**zs"))
# print(alphabet_war("z*z*z*zs"))
# print(alphabet_war("*wwwwww*z*"))
# print(alphabet_war("w****z"))
# print(alphabet_war("mb**qwwp**dm"))
