def even_fib(n):
    num1 = 0
    num2 = 1
    sum = 0

    while True:
        current_num = num1 + num2

        if current_num >= n:
            break

        if current_num % 2 == 0:
            sum += current_num

        num1 = num2
        num2 = current_num

    return sum


# print(even_fib(1))
# print(even_fib(2))
# print(even_fib(3))
# print(even_fib(5))
# print(even_fib(8))
# print(even_fib(10))
# print(even_fib(33))
# print(even_fib(25997544))
