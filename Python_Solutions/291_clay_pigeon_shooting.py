def shoot(results):
    p1_scores = 0
    p2_scores = 0

    for result in results:
        multiplier = 2 if result[1] else 1
        p1_scores += result[0]["P1"].count("X") * multiplier
        p2_scores += result[0]["P2"].count("X") * multiplier

    if p1_scores > p2_scores:
        return "Pete Wins!"
    elif p1_scores < p2_scores:
        return "Phil Wins!"
    else:
        return "Draw!"


# print(shoot([[{"P1": "XX", "P2": "XO"}, True], [{"P1": "OX", "P2": "OO"}, False], [{"P1": "XX", "P2": "OX"}, True]]))
# print(shoot([[{"P1": "XX", "P2": "XO"}, False], [{"P1": "OX", "P2": "XX"}, False], [{"P1": "OO", "P2": "XX"}, True]]))
# print(shoot([[{"P1": "OO", "P2": "XX"}, False], [{"P1": "OO", "P2": "XX"}, False], [{"P1": "XX", "P2": "OO"}, True]]))
# print(shoot([[{"P1": "XX", "P2": "XX"}, True], [{"P1": "XX", "P2": "OX"}, False], [{"P1": "OO", "P2": "OX"}, True]]))
# print(shoot([[{"P1": "XX", "P2": "XX"}, True], [{"P1": "OO", "P2": "OO"}, False], [{"P1": "XX", "P2": "XX"}, True]]))
