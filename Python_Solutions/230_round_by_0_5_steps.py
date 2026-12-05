def solution(n):
    int_part = int(n)
    decimal_part = n - int_part

    if decimal_part < 0.25:
        decimal_part = 0
    elif decimal_part < 0.75:
        decimal_part = 0.5
    else:
        decimal_part = 1

    return int_part + decimal_part


# print(solution(4.2))
# print(solution(4.25))
# print(solution(4.4))
# print(solution(4.6))
# print(solution(4.75))
# print(solution(4.8))
