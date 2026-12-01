def what_is_the_time(time_in_mirror):
    mirror_hours, mirror_minutes = time_in_mirror.split(":")

    minutes = 12 * 60 - (int(mirror_hours) * 60 + int(mirror_minutes)) % (12 * 60)

    hours = minutes // 60
    minutes -= hours * 60

    if hours == 0:
        hours = 12

    return f"{hours:02d}:{minutes:02d}"


# print(what_is_the_time("06:35"))
# print(what_is_the_time("11:59"))
# print(what_is_the_time("12:02"))
# print(what_is_the_time("04:00"))
# print(what_is_the_time("06:00"))
# print(what_is_the_time("12:00"))
