from math import prod


def num_primorial(n):
    primes = []
    i = 2

    while len(primes) < n:
        for num in range(2, (i // 2) + 1):
            if i % num == 0:
                break
        else:
            primes.append(i)

        i += 1

    return prod(primes)


# print(num_primorial(3))
# print(num_primorial(4))
# print(num_primorial(5))
# print(num_primorial(8))
# print(num_primorial(9))
