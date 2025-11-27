numbers = list(map(int, input("Введите числа через пробел: ").split()))
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)
