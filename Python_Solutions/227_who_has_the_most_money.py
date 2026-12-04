class Student:
    def __init__(self, name, fives, tens, twenties):
        self.name = name
        self.fives = fives
        self.tens = tens
        self.twenties = twenties


def calc_money(student):
    return student.fives * 5 + student.tens * 10 + student.twenties * 20


def most_money(students):
    sorted_students_by_money = [[s.name, calc_money(s)] for s in sorted(students, key=lambda s: (calc_money(s)), reverse=True)]
    max_money = max(s[1] for s in sorted_students_by_money)
    richest_students = [s[0] for s in sorted_students_by_money if s[1] == max_money]

    return "all" if len(students) > 1 and len(richest_students) == len(students) else richest_students[0]


# phil = Student("Phil", 2, 2, 1)
# cam = Student("Cameron", 2, 2, 0)
# geoff = Student("Geoff", 0, 3, 0)

# print(most_money([cam, geoff, phil]))
# print(most_money([cam, geoff]))
# print(most_money([geoff]))
