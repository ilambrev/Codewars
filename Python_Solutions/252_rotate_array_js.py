def rotate(xs: list, n: int) -> list:
    r = n % len(xs)
    
    if r == 0:
        return xs
    else:
        return xs[-r:] + xs[:len(xs)-r] if n >= 0 else xs[-r:len(xs)+r] + xs[:-r]


# print(rotate([1, 2, 3, 4, 5], 1))
# print(rotate([1, 2, 3, 4, 5], 2))
# print(rotate([1, 2, 3, 4, 5], 3))
# print(rotate([1, 2, 3, 4, 5], 4))
# print(rotate([1, 2, 3, 4, 5], 5))
# print(rotate([1, 2, 3, 4, 5], 0))

# print(rotate([1, 2, 3, 4, 5], -1))
# print(rotate([1, 2, 3, 4, 5], -2))
# print(rotate([1, 2, 3, 4, 5], -3))
# print(rotate([1, 2, 3, 4, 5], -4))
# print(rotate([1, 2, 3, 4, 5], -5))
