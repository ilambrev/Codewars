from itertools import permutations


def latest_clock(a, b, c, d):
    digits = [str(d) for d in ([a, b, c, d])]
    hours = [f"{h:02}" for h in range(23, -1, -1)]
    minutes = [f"{m:02}" for m in range(59, -1, -1)]

    time_combinations = []

    for hour in hours:
        for minute in minutes:
            time_combinations.append(f"{hour}{minute}")

    digits_combinations = ["".join(p) for p in set(permutations(digits))]

    for combination in time_combinations:
        if combination in digits_combinations:
            return f"{combination[:2]}:{combination[2:]}"

    return None


# print(latest_clock(1, 9, 8, 3))
# print(latest_clock(9, 1, 2, 5))