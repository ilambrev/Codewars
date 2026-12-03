from collections import Counter


def get_winner(ballots):
    winner = [[key, value] for key, value in sorted(Counter(ballots).items(), key=lambda b: b[1], reverse=True)][0]

    return winner[0] if winner[1] > len(ballots) / 2 else None


# print(get_winner(("A")))
# print(get_winner(("A", "A", "A", "B", "B", "B", "A")))
# print(get_winner(("A", "A", "A", "B", "B", "B")))
# print(get_winner(("A", "A", "A", "B", "C", "B")))
# print(get_winner(("A", "A", "B", "B", "C")))
