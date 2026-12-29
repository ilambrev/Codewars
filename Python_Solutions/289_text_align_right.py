def align_right(text, width):
    words = text.split()
    lines = []

    current_line = []
    symbols = 0

    for word in words:
        length = len(word)

        if current_line:
            length += 1

        if symbols + length <= width:
            current_line.append(word)
            symbols += length
        else:
            lines.append(" ".join(current_line))
            current_line.clear()
            symbols = 0
            current_line.append(word)
            symbols += length - 1

    lines.append(" ".join(current_line))

    return "\n".join(f"{' ' * (width - len(line))}{line}" for line in lines)


# print(align_right("abc def", 10))
# print(align_right("I take up the whole line", 24))
# print(align_right("Two lines, I am", 10))
