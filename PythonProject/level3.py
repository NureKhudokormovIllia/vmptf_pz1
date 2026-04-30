import datetime

print("Завдання 3.1:")
birth_year = int(input("Введіть ваш рік народження: "))
current_year = datetime.datetime.now().year
print(f"Ваш вік: {current_year - birth_year} років.\n")

print("Завдання 3.2:")
def get_even_numbers(numbers_list):
    return [num for num in numbers_list if num % 2 == 0]

sample_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"Парні числа з {sample_list}: {get_even_numbers(sample_list)}\n")

print("Завдання 3.3:")
class Calculator:
    def add(self, a, b): return a + b
    def subtract(self, a, b): return a - b
    def multiply(self, a, b): return a * b
    def divide(self, a, b):
        if b == 0:
            return "Помилка: ділення на нуль!"
        return a / b

calc = Calculator()
print(f"Приклад: 15 * 4 = {calc.multiply(15, 4)}\n")

print("Завдання 3.4:")
word = input("Введіть слово для перевірки на паліндром: ").strip().lower()
if word == word[::-1]:
    print("Це слово є паліндромом.")
else:
    print("Це слово не є паліндромом.")
