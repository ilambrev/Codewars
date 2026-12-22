def what_time_is_it(angle):
    hours = int(angle / 30)
    minutes = int((angle - hours * 30) * 2)

    if 0 <= angle < 30:
        hours += 12

    return f"{hours:02d}:{minutes:02d}"


# print(what_time_is_it(0))
# print(what_time_is_it(360))
# print(what_time_is_it(90))
# print(what_time_is_it(180))
# print(what_time_is_it(270))
# print(what_time_is_it(30))
