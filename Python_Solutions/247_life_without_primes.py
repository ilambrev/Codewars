prime_digits = {"2", "3", "5", "7"}


def has_non_prime_digit(num):
    num_str = str(num)

    return sum(1 for digit in num_str if digit not in prime_digits) == len(num_str)


def is_non_prime(num):
    if num == 1:
        return True

    for i in range(2, (num // 2) + 1):
        if num % i == 0:
            return True

    return False


def solve(n):
    num = 0
    index = 0

    while index <= n:
        num += 1

        if has_non_prime_digit(num) and is_non_prime(num):
            index += 1

    return num


# print(solve(10))
# print(solve(50))
# print(solve(100))
# print(solve(150))
# print(solve(200))
# print(solve(300))
# print(solve(400))
# print(solve(500))
# print(solve(1000))
# print(solve(2000))
# print(solve(3000))
