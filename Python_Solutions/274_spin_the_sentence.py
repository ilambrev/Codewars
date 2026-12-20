from string import ascii_letters


def spin_solve(sentence):
    words = sentence.split()

    for i in range(len(words)):
        word = words[i]
        is_last_letter = word[-1] in ascii_letters
        length = len(word) if is_last_letter else len(word) - 1

        if length > 6 or word.lower().count("t") >= 2:
            words[i] = word[::-1] if is_last_letter else word[:-1][::-1] + word[-1]
        elif length == 2 or word[-1] == ",":
            words[i] = word.upper() if is_last_letter else word[:-1].upper() + word[-1]
        elif length == 1:
            words[i] = "0" if is_last_letter else "0" + word[-1]

    return " ".join(words)

# print(spin_solve("Welcome."))
# print(spin_solve("If a man does not keep pace with his companions, perhaps it is because he hears a different drummer."))
# print(spin_solve("As Grainier drove along in the wagon behind a wide, slow, sand-colored mare, clusters of orange butterflies exploded off the purple blackish piles of bear sign and winked and winked and fluttered magically like leaves without trees."))
# print(spin_solve("You should check the mileage on your car since you've been driving it so much, and because it's starting to make weird noises."))
# print(spin_solve("Wherever you go, you can always find beauty."))
# print(spin_solve("Action is indeed, commmmmmmming."))
# print(spin_solve("Mother, please, help, me."))
# print(spin_solve("Jojojo, jojo, tata man kata."))
