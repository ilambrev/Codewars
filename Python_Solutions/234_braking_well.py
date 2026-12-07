from math import sqrt

g = 9.81
t = 1


def dist(v, mu):
    v = v * 1000 / 3600
    return v * v / (2 * mu * g) + v * t


def speed(d, mu):
    a = 1
    b = 2 * mu * g * t
    c = -2 * mu * g * d
    disc = b ** 2 - 4 * a * c

    return ((-b + sqrt(disc)) / 2) / (1000 / 3600)


# print(dist(144, 0.3))
# print(dist(92, 0.5))
# print(dist(142, 0.2))
# print(dist(96, 0.2))

# print(speed(159, 0.8))
# print(speed(164, 0.7))
# print(speed(153, 0.7))
# print(speed(88, 0.9))
