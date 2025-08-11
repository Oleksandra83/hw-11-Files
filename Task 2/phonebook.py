import json
import os

# === Нормалізація номера ===
def normalize_phone(phone: str) -> str:
    phone = phone.strip()
    if phone.startswith("+380") and len(phone) == 13 and phone[1:].isdigit():
        return phone
    elif phone.startswith("0") and len(phone) == 10 and phone.isdigit():
        return "+38" + phone
    else:
        raise ValueError("Неправильний формат номера. Введіть у форматі +380XXXXXXXXX або 0XXXXXXXXX")

# === Завантажити або створити книгу ===
def load_or_create_phonebook(filename):
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
            if isinstance(data, dict):
                return data
            else:
                print("Файл існує, але містить некоректні дані. Створюю новий файл.")
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump({}, f)
    return {}

# === Зберегти книгу ===
def save_phonebook(filename, phonebook):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(phonebook, f, indent=2, ensure_ascii=False)

# === Меню ===
def menu():
    print("""
=== PHONEBOOK MENU ===
1. Додати новий контакт
2. Пошук за ім'ям
3. Пошук за прізвищем
4. Пошук за повним ім'ям
5. Пошук за номером телефону
6. Пошук за містом
7. Пошук за областю
8. Видалити запис за телефоном
9. Оновити запис за телефоном
0. Вийти і зберегти
""")

# === Додати контакт ===
def add_entry(phonebook):
    try:
        raw_phone = input("Введіть номер телефону: ")
        phone = normalize_phone(raw_phone)

        if phone in phonebook:
            print("Контакт з цим номером вже існує.")
            return

        first = input("Ім'я: ").strip()
        last = input("Прізвище: ").strip()
        city = input("Місто: ").strip()
        state = input("Область: ").strip()

        phonebook[phone] = {
            "first_name": first,
            "last_name": last,
            "city": city,
            "state": state
        }
        print("Контакт додано.")

    except ValueError as ve:
        print(ve)

# === Пошук за полем ===
def search(phonebook, key, value):
    results = [
        {**info, "phone": phone}
        for phone, info in phonebook.items()
        if info.get(key, '').lower() == value.lower()
    ]
    if results:
        for r in results:
            print(f"{r['phone']} → {r['first_name']} {r['last_name']} ({r['city']}, {r['state']})")
    else:
        print("Нічого не знайдено.")

# === Пошук за повним ім'ям ===
def search_full_name(phonebook):
    name = input("Введіть повне ім'я (Ім'я Прізвище): ").strip().lower()
    results = [
        {**info, "phone": phone}
        for phone, info in phonebook.items()
        if f"{info['first_name'].lower()} {info['last_name'].lower()}" == name
    ]
    if results:
        for r in results:
            print(f"{r['phone']} → {r['first_name']} {r['last_name']} ({r['city']}, {r['state']})")
    else:
        print("Нічого не знайдено.")

# === Пошук за телефоном ===
def search_phone(phonebook):
    try:
        phone = normalize_phone(input("Введіть номер: "))
        if phone in phonebook:
            entry = phonebook[phone]
            print(f"{phone} → {entry['first_name']} {entry['last_name']} ({entry['city']}, {entry['state']})")
        else:
            print("Номер не знайдено.")
    except ValueError as ve:
        print(ve)

# === Видалення ===
def delete_entry(phonebook):
    try:
        phone = normalize_phone(input("Номер для видалення: "))
        if phone in phonebook:
            del phonebook[phone]
            print("Контакт видалено.")
        else:
            print("Номер не знайдено.")
    except ValueError as ve:
        print(ve)

# === Оновлення ===
def update_entry(phonebook):
    try:
        phone = normalize_phone(input("Номер для оновлення: "))
        if phone not in phonebook:
            print("Номер не знайдено.")
            return

        entry = phonebook[phone]
        print("Залиште порожнім, щоб не змінювати значення.")
        first = input(f"Ім'я ({entry['first_name']}): ").strip() or entry['first_name']
        last = input(f"Прізвище ({entry['last_name']}): ").strip() or entry['last_name']
        city = input(f"Місто ({entry['city']}): ").strip() or entry['city']
        state = input(f"Область ({entry['state']}): ").strip() or entry['state']

        phonebook[phone] = {
            "first_name": first,
            "last_name": last,
            "city": city,
            "state": state
        }
        print("Контакт оновлено.")

    except ValueError as ve:
        print(ve)

# === Головна функція ===
def main():
    filename = "phonebook.json"
    phonebook = load_or_create_phonebook(filename)

    while True:
        menu()
        choice = input("Оберіть опцію: ").strip()
        if choice == "1":
            add_entry(phonebook)
        elif choice == "2":
            value = input("Ім'я: ").strip()
            search(phonebook, "first_name", value)
        elif choice == "3":
            value = input("Прізвище: ").strip()
            search(phonebook, "last_name", value)
        elif choice == "4":
            search_full_name(phonebook)
        elif choice == "5":
            search_phone(phonebook)
        elif choice == "6":
            value = input("Місто: ").strip()
            search(phonebook, "city", value)
        elif choice == "7":
            value = input("Область: ").strip()
            search(phonebook, "state", value)
        elif choice == "8":
            delete_entry(phonebook)
        elif choice == "9":
            update_entry(phonebook)
        elif choice == "0":
            save_phonebook(filename, phonebook)
            print("Зміни збережено. До побачення!")
            break
        else:
            print("Невірна опція.")

if __name__ == "__main__":
    main()
