print("Завдання 1.1:")
for i in range(1, 11):
    print(i, end=" ")
print("\n")

print("Завдання 1.2:")
name = input("Введіть ваше ім'я: ")
print(f"Привіт, {name}!")
print()

print("Завдання 1.3:")
num1 = float(input("Введіть перше число: "))
num2 = float(input("Введіть друге число: "))
print(f"Сума: {num1 + num2}\n")

print("Завдання 1.4:")
def print_minimum(a, b, c):
    print(f"Найменше число серед {a}, {b}, {c} — це {min(a, b, c)}")

print_minimum(10, 5, 8)
