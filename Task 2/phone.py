import json
import sys
import os

# Ім'я файлу JSON за замовчуванням
DEFAULT_PHONEBOOK_FILE = "phonebook.json"


def load_phonebook(filename: str) -> list:
    """
    Завантажує дані телефонної книги з JSON-файлу.

    Аргументи:
        filename (str): Ім'я файлу JSON.

    Повертає:
        list: Список словників, що представляють записи телефонної книги.

    Викликає:
        FileNotFoundError: Якщо файл не знайдено.
        json.JSONDecodeError: Якщо файл JSON пошкоджений або має некоректний формат.
    """
    if not os.path.exists(filename):
        # Якщо файл не існує, явно викликаємо FileNotFoundError, як того вимагає завдання.
        raise FileNotFoundError(f"Файл телефонної книги '{filename}' не знайдено.")

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
            # Перевіряємо, чи завантажені дані є списком.
            if not isinstance(data, list):
                raise json.JSONDecodeError("Некоректний формат файлу JSON: очікувався список", doc=f.read(), pos=0)
            return data
    except json.JSONDecodeError as e:
        print(f"Помилка: Файл '{filename}' пошкоджений або має некоректний формат JSON.")
        raise  # Повторно викликаємо помилку, щоб зупинити програму
    except IOError as e:
        print(f"Помилка при читанні файлу '{filename}': {e}")
        raise  # Повторно викликаємо помилку


def save_phonebook(filename: str, data: list):
    """
    Зберігає дані телефонної книги у JSON-файл.

    Аргументи:
        filename (str): Ім'я файлу JSON.
        data (list): Список словників, що представляють записи телефонної книги.
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"\nДані збережено у '{filename}'.")
    except IOError as e:
        print(f"Помилка при збереженні файлу '{filename}': {e}")


def display_entry(entry: dict):
    """Виводить один запис телефонної книги у читабельному форматі."""
    print("-" * 30)
    print(f"  Ім'я: {entry.get('first_name', 'N/A')}")
    print(f"  Прізвище: {entry.get('last_name', 'N/A')}")
    print(f"  Телефон: {entry.get('telephone_number', 'N/A')}")
    print(f"  Місто/Штат: {entry.get('city_or_state', 'N/A')}")
    print("-" * 30)


def add_entry(phonebook_data: list):
    """Додає новий запис до телефонної книги."""
    print("\n--- Додати новий запис ---")
    first_name = input("Введіть ім'я: ").strip()
    last_name = input("Введіть прізвище: ").strip()
    telephone_number = input("Введіть номер телефону (унікальний): ").strip()
    city_or_state = input("Введіть місто/штат: ").strip()

    # Перевірка на унікальність номера телефону
    if any(entry['telephone_number'] == telephone_number for entry in phonebook_data):
        print(f"Помилка: Номер телефону '{telephone_number}' вже існує.")
        return

    new_entry = {
        "first_name": first_name,
        "last_name": last_name,
        "telephone_number": telephone_number,
        "city_or_state": city_or_state
    }
    phonebook_data.append(new_entry)
    print("Запис успішно додано.")


def search_entries(phonebook_data: list):
    """Шукає записи за різними критеріями."""
    print("\n--- Пошук записів ---")
    print("Поля для пошуку: 1. Ім'я, 2. Прізвище, 3. Повне ім'я, 4. Телефон, 5. Місто/Штат")

    choice = input("Оберіть поле для пошуку (1-5): ").strip()
    query = input("Введіть значення для пошуку: ").strip().lower()  # Пошук без урахування регістру

    found_entries = []

    for entry in phonebook_data:
        match = False
        if choice == '1' and query in entry.get('first_name', '').lower():
            match = True
        elif choice == '2' and query in entry.get('last_name', '').lower():
            match = True
        elif choice == '3':  # Повне ім'я
            full_name = f"{entry.get('first_name', '')} {entry.get('last_name', '')}".strip().lower()
            if query in full_name:
                match = True
        elif choice == '4' and query in entry.get('telephone_number', '').lower():
            match = True
        elif choice == '5' and query in entry.get('city_or_state', '').lower():
            match = True

        if match:
            found_entries.append(entry)

    if found_entries:
        print("\nЗнайдені записи:")
        for entry in found_entries:
            display_entry(entry)
    else:
        print("Записів за вашим запитом не знайдено.")


def delete_entry(phonebook_data: list):
    """Видаляє запис за номером телефону."""
    print("\n--- Видалити запис ---")
    phone_to_delete = input("Введіть номер телефону для видалення: ").strip()

    original_len = len(phonebook_data)
    # Створюємо новий список без запису, який потрібно видалити.
    # Це безпечніше, ніж видалення під час ітерації.
    phonebook_data[:] = [entry for entry in phonebook_data if entry['telephone_number'] != phone_to_delete]

    if len(phonebook_data) < original_len:
        print(f"Запис з номером '{phone_to_delete}' успішно видалено.")
    else:
        print(f"Запис з номером '{phone_to_delete}' не знайдено.")


def update_entry(phonebook_data: list):
    """Оновлює запис за номером телефону."""
    print("\n--- Оновити запис ---")
    phone_to_update = input("Введіть номер телефону запису, який потрібно оновити: ").strip()

    found_entry = None
    for entry in phonebook_data:
        if entry['telephone_number'] == phone_to_update:
            found_entry = entry
            break

    if found_entry:
        print("Знайдено запис для оновлення:")
        display_entry(found_entry)

        print("\nОберіть поле для оновлення:")
        print("1. Ім'я")
        print("2. Прізвище")
        print("3. Телефон")
        print("4. Місто/Штат")

        field_choice = input("Ваш вибір (1-4): ").strip()
        new_value = input("Введіть нове значення: ").strip()

        if field_choice == '1':
            found_entry['first_name'] = new_value
        elif field_choice == '2':
            found_entry['last_name'] = new_value
        elif field_choice == '3':
            # Перевіряємо унікальність нового номера перед оновленням
            if any(e['telephone_number'] == new_value for e in phonebook_data if e is not found_entry):
                print(f"Помилка: Номер телефону '{new_value}' вже існує.")
                return
            found_entry['telephone_number'] = new_value
        elif field_choice == '4':
            found_entry['city_or_state'] = new_value
        else:
            print("Некоректний вибір поля.")
            return

        print("Запис успішно оновлено.")
    else:
        print(f"Запис з номером '{phone_to_update}' не знайдено.")


def main():
    """Основна функція додатка телефонної книги."""
    phonebook_filename = DEFAULT_PHONEBOOK_FILE

    # Отримуємо ім'я файлу з аргументів командного рядка, якщо воно надано.
    if len(sys.argv) > 1:
        phonebook_filename = sys.argv[1]

    phonebook_data = []

    # Намагаємося завантажити дані. Якщо файл не знайдено або пошкоджено,
    # ініціалізуємо порожню книгу або виходимо з помилкою.
    try:
        phonebook_data = load_phonebook(phonebook_filename)
        print(f"Дані успішно завантажено з '{phonebook_filename}'.")
    except FileNotFoundError as e:
        print(f"Попередження: {e}. Створюється нова порожня телефонна книга.")
        phonebook_data = []  # Починаємо з порожнього списку, якщо файл не знайдено
    except json.JSONDecodeError:  # Помилка JSON вже оброблена в load_phonebook, але краще бути впевненим.
        print(f"Помилка: Файл '{phonebook_filename}' має некоректний формат JSON. Вихід.")
        sys.exit(1)  # Виходимо з кодом помилки

    while True:
        print("\n--- Меню Телефонної книги ---")
        print("1. Додати новий запис")
        print("2. Шукати запис")
        print("3. Видалити запис")
        print("4. Оновити запис")
        print("5. Вийти")

        choice = input("Ваш вибір: ").strip()

        if choice == '1':
            add_entry(phonebook_data)
        elif choice == '2':
            search_entries(phonebook_data)
        elif choice == '3':
            delete_entry(phonebook_data)
        elif choice == '4':
            update_entry(phonebook_data)
        elif choice == '5':
            save_phonebook(phonebook_filename, phonebook_data)
            print("Дякуємо за використання Телефонної книги. До побачення!")
            break
        else:
            print("Некоректний вибір. Будь ласка, спробуйте ще раз.")


# Точка входу в програму
if __name__ == "__main__":
    main()
