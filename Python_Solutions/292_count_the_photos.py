def count_photos(road):
    r_car = 0
    l_car = 0
    photos = 0

    for i in range(len(road)):
        if road[i] == ".":
            photos += r_car
        elif road[i] == ">":
            r_car += 1

        if road[-i-1] == ".":
            photos += l_car
        elif road[-i-1] == "<":
            l_car += 1

    return photos


# print(count_photos(">.>..<"))
# print(count_photos(".><.>>.<<"))
# print(count_photos(".>>>"))
# print(count_photos(">..<<.>.<."))
# print(count_photos(".<>>..><.<<<<<."))
# print(count_photos("<..>>..>>.><.<.><..<"))
# print(count_photos("<<."))
# print(count_photos(">>><<<"))
# print(count_photos("..<>.>>.><>>.<<<.<>>.>.>>>>>..><<.>.>>..>.>>><><>."))
