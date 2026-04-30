import requests

print("Завдання 4.2 (Робота з власним ASP.NET API):")

api_url = "http://localhost:5288/api/books"

try:
    print("Звернення до локального API...")
    response = requests.get(api_url)

    if response.status_code == 200:
        books_data = response.json()
        print("\nОтримано дані з нашого API:")

        for book in books_data:
            print(f"- '{book['title']}' ({book['year']}), автор: {book['author']}")
    else:
        print(f"Помилка сервера. Статус-код: {response.status_code}")

except requests.exceptions.ConnectionError:
    print("Не вдалося з'єднатися з API.")
    print("Переконайтеся, що ваш ASP.NET додаток запущений (dotnet run) і URL вказано правильно.")
except Exception as e:
    print(f"Виникла непередбачувана помилка: {e}")

print()
