class Animal:
    def __init__(self, name, number_of_legs):
        self.name = name
        self.number_of_legs = number_of_legs


def sort_animals(lst: list) -> list:
    return sorted(lst, key=lambda a: (a.number_of_legs, a.name))


# animals = [
#     Animal("Cat", 4),
#     Animal("Snake", 0),
#     Animal("Dog", 4),
#     Animal("Centipede", 50),
#     Animal("Human", 2),
#     Animal("Bird", 2),
#     Animal("Cow", 4),
#     Animal("Ant", 6)
# ]

# print(sort_animals(animals)[0].name)
# print(sort_animals(animals)[0].number_of_legs)

# print(sort_animals(animals)[1].name)
# print(sort_animals(animals)[1].number_of_legs)

# print(sort_animals(animals)[2].name)
# print(sort_animals(animals)[2].number_of_legs)

# print(sort_animals(animals)[3].name)
# print(sort_animals(animals)[3].number_of_legs)

# print(sort_animals(animals)[4].name)
# print(sort_animals(animals)[4].number_of_legs)

# print(sort_animals(animals)[5].name)
# print(sort_animals(animals)[5].number_of_legs)

# print(sort_animals(animals)[6].name)
# print(sort_animals(animals)[6].number_of_legs)

# print(sort_animals(animals)[7].name)
# print(sort_animals(animals)[7].number_of_legs)
