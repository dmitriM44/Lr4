from functools import reduce

while True:
    try:
        number = int(input("Введите число для вычисления факториала: "))
        if number < 0:
            print("Ошибка: число не может быть отрицательным.")
            continue
        break
    except ValueError:
        print("Ошибка ввода. Пожалуйста, введите целое число.")
if number == 0 :
    number = 1
factorial = reduce(lambda x, y: x * y, range(1, number + 1))
print(factorial)
