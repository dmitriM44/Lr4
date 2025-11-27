from functools import reduce

n = int(input("Введите число для вычисления факториала: "))
factorial = reduce(lambda x, y: x * y, range(1, n + 1))
print(factorial)
