def name_in_str(strng: str, name: str) -> bool:
    strng_lower = strng.lower()
    name_lower = name.lower()
    index = strng_lower.find(name_lower[0])

    if index == -1:
        return False

    for i in range(1, len(name_lower)):
        current_index = strng_lower.find(name_lower[i], index + 1)

        if current_index == -1:
            return False

        index = current_index

    return True


# print(name_in_str("Across the rivers", "chris"))
# print(name_in_str("Next to a lake", "chris"))
# print(name_in_str("Under a sea", "chris"))
# print(name_in_str("A crew that boards the ship", "chris"))
# print(name_in_str("A live son", "Allison"))
# print(name_in_str("Just enough nice friends", "Jennifer"))
# print(name_in_str("thomas", "Thomas"))
# print(name_in_str("pippippi", "Pippi"))
# print(name_in_str("pipipp", "Pippi"))
# print(name_in_str("ppipip", "Pippi"))
