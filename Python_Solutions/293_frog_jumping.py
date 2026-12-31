def solution(a):
    visited_indices = {0}
    jumps = 0
    i = 0

    while True:
        jumps += 1
        next_index = i + a[i]

        if next_index in visited_indices:
            jumps = -1
            break
        else:
            visited_indices.add(next_index)

        if next_index < 0 or next_index > len(a) - 1:
            break
        else:
            i = next_index

    return jumps


# print(solution([1, 2, 2, -1]))
# print(solution([1, 2, 1, 5]))
# print(solution([1, -1]))
