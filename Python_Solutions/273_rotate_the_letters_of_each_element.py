def is_rotation(city1, city2):
    if len(city1) == len(city2) and "".join(sorted(city1)) == "".join(sorted(city2)):
        for i in range(len(city2)):
            rotation = city2[i:] + city2[0:i]
            if rotation == city1:
                return True

    return False


def group_cities(seq):
    unique_cities = [[city.lower(), city] for city in set(seq)]
    groups = {}

    for city_lower, city_normal in unique_cities:
        is_member = False

        for city in groups.keys():
            if is_rotation(city, city_lower):
                groups[city].append(city_normal)
                is_member = True
                break

        if not is_member:
            groups[city_lower] = [city_normal]

    return sorted((sorted(group) for group in groups.values()), key=lambda g: (-len(g), g[0]))


# print(group_cities(["Tokyo", "London", "Rome", "Donlon", "Kyoto", "Paris", "Okyot"]))
# print(group_cities(["Tokyo", "London", "Rome", "Donlon"]))
# print(group_cities(["Rome", "Rome", "Rome", "Donlon", "London"]))
# print(group_cities(["Ab", "Aa"]))
# print(group_cities([]))
