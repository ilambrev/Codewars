def get_max_length(column):
    return max(len(item) for item in column)


def columnize(items, columns_count):
    rows = [items[i:i+columns_count] for i in range(0, len(items), columns_count)]

    for i in range(len(rows[0])):
        column = []

        current_rows = len(rows) if i < len(rows[-1]) else len(rows) - 1
        for j in range(current_rows):
            column.append(rows[j][i])

        max_length = get_max_length(column)

        for k in range(len(column)):
            rows[k][i] = f"{column[k]}{' ' * (max_length - len(column[k]))}"

    return "\n".join(" | ".join(row) for row in rows)


# print(columnize(["1", "12", "123", "1234", "12345", "123456"], 1))
# print(columnize(["1", "12", "123", "1234", "12345", "123456"], 3))
# print(columnize(["1", "12", "123", "1234", "12345", "123456"], 5))
# print(columnize(["1", "12", "123", "1234", "12345", "123456"], 999))
# print(columnize(["", "12", "123", "", "12345", ""], 2))
# print(columnize(["", "", "", ""], 2))
# print(columnize(["1          ", "12", "123", "1234", "12345", "      "], 2))
