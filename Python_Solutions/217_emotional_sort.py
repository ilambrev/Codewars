def sort_emotions(arr, order):
    emotions = {
        ":D": 1,
        ":)": 2,
        ":|": 3,
        ":(": 4,
        "T_T": 5
    }

    return sorted(arr, key=lambda e: emotions[e], reverse=not order)


# print(sort_emotions([":D", "T_T", ":D", ":("], True))
# print(sort_emotions(["T_T", ":D", ":(", ":("], True))
# print(sort_emotions([":)", "T_T", ":)", ":D", ":D"], True))
# print(sort_emotions([":D", "T_T", ":D", ":("], False))
# print(sort_emotions(["T_T", ":D", ":(", ":("], False))
# print(sort_emotions([":)", "T_T", ":)", ":D", ":D"], False))
# print(sort_emotions([], False))
# print(sort_emotions([], True))
