def next_bigger(n):
    digits = [num for num in str(n)]

    for i in range(len(digits) - 1, 0, -1):
        previous_digit = digits[i-1]
        current_digit = digits[i]

        if int(current_digit) > int(previous_digit):
            tail = digits[i:]
            min_greater_digit = next((d for d in sorted(tail) if int(d) > int(previous_digit)), current_digit)
            digits[i-1] = min_greater_digit
            tail.remove(min_greater_digit)
            tail.append(previous_digit)
            tail.sort()
            digits = digits[:i] + tail

            return int("".join(digits))

    return -1


# print(next_bigger(12))
# print(next_bigger(21))
# print(next_bigger(513))
# print(next_bigger(2017))
# print(next_bigger(414))
# print(next_bigger(144))
