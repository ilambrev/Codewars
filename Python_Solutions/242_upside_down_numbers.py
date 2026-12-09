def is_num_upside_down(num):
    digits_rotations = {
        "0": "0",
        "1": "1",
        "6": "9",
        "8": "8",
        "9": "6"
    }

    return str(num) == "".join(digits_rotations[digit] if digit in digits_rotations else "?" for digit in str(num)[::-1])


def solve(a, b):
    return len([num for num in range(a, b) if is_num_upside_down(num)])


# print(solve(0, 10))
# print(solve(10, 100))
# print(solve(100, 1000))
# print(solve(1000, 10000))
# print(solve(10000, 15000))
# print(solve(15000, 20000))
# print(solve(60000, 70000))
# print(solve(60000, 130000))
