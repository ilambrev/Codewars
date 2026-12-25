def count_segment_switches(display_size: int, sequence: list[int]) -> int:
    digits_segments = {
        -1: [0, 0, 0, 0, 0, 0, 0],
        0: [1, 1, 1, 1, 1, 1, 0],
        1: [0, 1, 1, 0, 0, 0, 0],
        2: [1, 1, 0, 1, 1, 0, 1],
        3: [1, 1, 1, 1, 0, 0, 1],
        4: [0, 1, 1, 0, 0, 1, 1],
        5: [1, 0, 1, 1, 0, 1, 1],
        6: [1, 0, 1, 1, 1, 1, 1],
        7: [1, 1, 1, 0, 0, 0, 0],
        8: [1, 1, 1, 1, 1, 1, 1],
        9: [1, 1, 1, 1, 0, 1, 1]
    }
    initial_state = [[0, 0, 0, 0, 0, 0, 0] for _ in range(display_size)]
    number_of_switches = 0

    for number in sequence:
        digits = [int(digit) for digit in str(number)]

        if len(digits) < display_size:
            digits = [-1] * (display_size - len(digits)) + digits

        for i in range(len(digits)):
            digit_segments = digits_segments[digits[i]]

            for j in range(len(digit_segments)):
                if initial_state[i][j] != digit_segments[j]:
                    number_of_switches += 1
                    initial_state[i][j] = digit_segments[j]

    return number_of_switches


# print(count_segment_switches(1, [0]))
# print(count_segment_switches(1, [1]))
# print(count_segment_switches(1, [2]))
# print(count_segment_switches(1, [3]))
# print(count_segment_switches(1, [4]))
# print(count_segment_switches(1, [5]))
# print(count_segment_switches(1, [6]))
# print(count_segment_switches(1, [7]))
# print(count_segment_switches(1, [8]))
# print(count_segment_switches(1, [9]))
# print(count_segment_switches(1, [2, 3, 7]))
# print(count_segment_switches(1, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]))
# print(count_segment_switches(2, [14, 8, 0, 8, 11, 10, 12]))
