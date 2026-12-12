import re


def zero_plentiful(arr: list[int]) -> int:
    arr_str = "".join(str(num) if num != 0 else "z" for num in arr)
    zeroes_sequences = re.findall(r"z+", arr_str)
    small_sequences = sum(1 for z in zeroes_sequences if len(z) < 4)

    return len(zeroes_sequences) if small_sequences == 0 else 0


# print(zero_plentiful([3]))
# print(zero_plentiful([0, 0, 0, 0, 0, 0]))
# print(zero_plentiful([0, 2, 19, 4, 4]))
# print(zero_plentiful([0, 0, 0, 0, 1, 0, 0, 0]))
# print(zero_plentiful([0, 0, 0, 1, 0, 0, 0, 0]))
# print(zero_plentiful([1, 0, 0, 0, 0, 5, 4, 0, 0, 0, 0, 0]))
# print(zero_plentiful([-3, 2, 1, 3, -1, -2]))
# print(zero_plentiful([]))
# print(zero_plentiful([0, 2, 0, 0, 0, 0, 3, 4, 5, 0, 0, 0, 0, 0]))
# print(zero_plentiful([10, 0, 0, 0]))
