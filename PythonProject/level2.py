print("Завдання 2.1:")
n1 = float(input("Введіть перше число: "))
n2 = float(input("Введіть друге число: "))
n3 = float(input("Введіть третє число: "))
print(f"Середнє значення: {(n1 + n2 + n3) / 3}\n")

print("Завдання 2.2:")
for i in range(1, 21):
    print(f"Число: {i}, Квадрат: {i**2}")
print()

print("Завдання 2.3:")
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

prime_check = int(input("Введіть число для перевірки на простоту: "))
if is_prime(prime_check):
    print("Число є простим.")
else:
    print("Число не є простим.")
print()

print("Завдання 2.4:")
def reverse_string(s):
    return s[::-1]

print(f"Обернений варіант слова 'hello': {reverse_string('hello')}")
