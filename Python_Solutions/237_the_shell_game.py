def find_the_ball(start, swaps):
    ball_position = start

    for swap in swaps:
        if ball_position == swap[0]:
            ball_position = swap[1]
        elif ball_position == swap[1]:
            ball_position = swap[0]

    return ball_position


# print(find_the_ball(5, []))
# print(find_the_ball(0, [(0, 1), (2, 1), (0, 1)]))
