def solution(*args):
    arguments_values = list(*locals().values())

    return len(arguments_values) != len(set(arguments_values))


# print(solution(1, 2, 3, 1, 2))
# print(solution())
# print(solution(1, 1))
# print(solution(1, 0))
# print(solution("a", "b"))
# print(solution("a", "b", "a"))
# print(solution(1, 2, 42, 3, 4, 5, 42))
# print(solution("a", "b", "c", "d"))
# print(solution("a", "b", "c", "d"))
# print(solution("a", "b", "c", "c"))
# print(solution("a", "b", "c", "d", "e", "f", "f", "b"))
