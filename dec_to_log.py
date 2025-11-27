import logging

logging.basicConfig(level=logging.INFO)

def log_function_call(func):
    def wrapper(*args, **kwargs):
        args_str = ", ".join(map(str, args))
        logging.info(f"Вызвана функция: {func.__name__} с аргументами: {args_str}")
        return func(*args, **kwargs)
    return wrapper

@log_function_call
def add(a, b):
    return a + b

while True:
    try:
        a = int(input("Введите первое число: "))
        b = int(input("Введите второе число: "))
        break
    except ValueError:
        print("Ошибка ввода. Пожалуйста, введите целые числа.")

print(add(a, b))
