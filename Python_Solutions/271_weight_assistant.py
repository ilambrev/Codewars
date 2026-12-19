def assistance(weight):
    barbell_weight = 20
    lock_weight = 2.5
    base_weight = barbell_weight + 2 * lock_weight
    weights = [[25, "red"], [20, "blue"], [15, "yellow"], [10, "green"], [5, "black"], [2.5, "orange"], [1.25, "white"]]

    if weight == barbell_weight:
        return "Nothing to hang"
    elif weight < base_weight:
        return "Error"
    else:
        diff = weight - base_weight

        if diff == 0:
            return "Only lock"

        weight_set = []

        for w in weights:

            pairs_of_kind = int(diff / (2 * w[0]))

            if pairs_of_kind > 0:
                weight_set.append([pairs_of_kind, w[1]])
                diff -= pairs_of_kind * 2 * w[0]

        if diff > 0:
            return "Error"
        else:
            return ", ".join(f"{pair[0]} {pair[1]}{'s' if pair[0] > 1 else ''}" for pair in weight_set) + ", lock"


# print(assistance(0))
# print(assistance(20))
# print(assistance(22.5))
# print(assistance(25))
# print(assistance(30))
# print(assistance(35))
# print(assistance(50))
# print(assistance(65))
# print(assistance(100))
# print(assistance(102.5))
# print(assistance(103))
# print(assistance(345))
# print(assistance(105))
