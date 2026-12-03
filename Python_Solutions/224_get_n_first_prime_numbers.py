def is_prime(num):
    for i in range(2, 1 + num // 2):
        if num % i == 0:
            return False

    return True


def get_primes(n: int) -> list[int]:
    primes = []
    num = 2

    while len(primes) < n:
        if is_prime(num):
            primes.append(num)

        num += 1

    return primes


# print(get_primes(1))
# print(get_primes(2))
# print(get_primes(3))
