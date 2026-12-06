def calculate_name_ascii_sum(first_name):
    return sum(ord(symbol) for symbol in first_name)


def find_odd_names(lst):
    return [developer for developer in lst if calculate_name_ascii_sum(developer["firstName"]) % 2 != 0]


# list1 = [
#     {"firstName": "Aba", "lastName": "N.", "country": "Ghana", "continent": "Africa", "age": 21, "language": "Python"},
#     {"firstName": "Abb", "lastName": "O.", "country": "Israel", "continent": "Asia", "age": 39, "language": "Java"}
# ]

# list2 = [
#     {"firstName": "Aba", "lastName": "N.", "country": "Ghana", "continent": "Africa", "age": 21, "language": "Python"},
# ]

# print(find_odd_names(list1))
# print(find_odd_names(list2))
