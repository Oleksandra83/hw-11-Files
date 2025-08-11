file_name = "myfile.txt"

print(f"Читаємо вміст файлу '{file_name}'...")

try:
    with open(file_name, 'r', encoding='utf-8') as f:
        content = f.read()
        print(f"\nВміст файлу '{file_name}':")
        print(content)
    print("Читання завершено.")
except FileNotFoundError:
    print(f"Помилка: Файл '{file_name}' не знайдено. Переконайтеся, що він існує.")
except IOError as e:
    print(f"Помилка при читанні файлу '{file_name}': {e}")