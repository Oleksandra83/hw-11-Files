file_name = "myfile.txt"

print(f"Створюємо та записуємо в файл '{file_name}'...")

try:
    with open(file_name, 'w', encoding='utf-8') as f:
        f.write("Hello file world!\n")
    print(f"Рядок 'Hello file world!' успішно записано у '{file_name}'.")
except IOError as e:
    print(f"Помилка при записі в файл '{file_name}': {e}")