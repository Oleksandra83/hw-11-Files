
import json
import os
import sys
from functools import wraps


def autosave(method):
    """Декоратор, який автоматично зберігає книгу після змін."""
    @wraps(method)
    def wrapper(self, *args, **kwargs):
        result = method(self, *args, **kwargs)
        self._save_to_json()
        return result
    return wrapper


class Phonebook:
    def __init__(self, filename):
        self._filename = filename
        self._entries = []
        self._index = 0  # для ітератора

        if os.path.exists(self._filename):
            try:
                with open(self._filename, "r", encoding="utf-8") as f:
                    self._entries = json.load(f)
                print(f"Дані завантажено з '{self._filename}'.")
            except json.JSONDecodeError:
                raise ValueError(f"Файл '{self._filename}' пошкоджений.")
        else:
            raise FileNotFoundError(f"Файл '{self._filename}' не знайдено.")

    @property
    def count(self):
        """Повертає кількість записів."""
        return len(self._entries)

    def __iter__(self):
        self._index = 0
        return self

    def __next__(self):
        if self._index < len(self._entries):
            entry = self._entries[self._index]
            self._index += 1
            return entry
        raise StopIteration

    def _save_to_json(self):
        with open(self._filename, "w", encoding="utf-8") as f:
            json.dump(self._entries, f, ensure_ascii=False, indent=4)

    @autosave
    def add_entry(self):
        first_name = input("Ім'я: ").strip()
        last_name = input("Прізвище: ").strip()
        telephone = input("Телефон: ").strip()
        city_state = input("Місто/Штат: ").strip()

        if not all([first_name, last_name, telephone, city_state]):
            print("Усі поля обов'язкові!")
            return

        self._entries.append({
            "first_name": first_name,
            "last_name": last_name,
            "full_name": f"{first_name} {last_name}",
            "telephone": telephone,
            "city_state": city_state
        })
        print("Запис додано.")

    def _display_entries(self, entries):
        if not entries:
            print("Нічого не знайдено.")
            return
        for e in entries:
            print(f"{e['full_name']} | {e['telephone']} | {e['city_state']}")

    def _search(self, key, value):
        """Поліморфний пошук по будь-якому ключу."""
        value = value.strip().lower()
        results = [e for e in self._entries if e[key].lower() == value]
        self._display_entries(results)

    def search_by_first_name(self):
        self._search("first_name", input("Ім'я: "))

    def search_by_last_name(self):
        self._search("last_name", input("Прізвище: "))

    def search_by_full_name(self):
        self._search("full_name", input("Повне ім'я: "))

    def search_by_telephone(self):
        tel = input("Телефон: ").strip()
        results = [e for e in self._entries if e["telephone"] == tel]
        self._display_entries(results)

    def search_by_city_state(self):
        city_state = input("Місто/Штат: ").strip().lower()
        results = [e for e in self._entries if city_state in e["city_state"].lower()]
        self._display_entries(results)

    @autosave
    def delete_entry(self):
        tel = input("Телефон для видалення: ").strip()
        before = len(self._entries)
        self._entries = [e for e in self._entries if e["telephone"] != tel]
        if len(self._entries) < before:
            print("Запис видалено.")
        else:
            print("Запис не знайдено.")

    @autosave
    def update_entry(self):
        tel = input("Телефон для оновлення: ").strip()
        for e in self._entries:
            if e["telephone"] == tel:
                new_first = input(f"Нове ім'я ({e['first_name']}): ").strip() or e['first_name']
                new_last = input(f"Нове прізвище ({e['last_name']}): ").strip() or e['last_name']
                new_city = input(f"Нове місто/штат ({e['city_state']}): ").strip() or e['city_state']

                e['first_name'] = new_first
                e['last_name'] = new_last
                e['city_state'] = new_city
                e['full_name'] = f"{new_first} {new_last}"
                print("Запис оновлено.")
                return
        print("Запис не знайдено.")


def main():
    if len(sys.argv) != 2:
        print("Використання: python script.py <phonebook.json>")
        sys.exit(1)

    try:
        pb = Phonebook(sys.argv[1])
    except (FileNotFoundError, ValueError) as e:
        print(e)
        sys.exit(1)

    menu = {
        "1": pb.add_entry,
        "2": pb.search_by_first_name,
        "3": pb.search_by_last_name,
        "4": pb.search_by_full_name,
        "5": pb.search_by_telephone,
        "6": pb.search_by_city_state,
        "7": pb.delete_entry,
        "8": pb.update_entry,
        "9": lambda: sys.exit(0)
    }

    while True:
        print("\n--- Меню ---")
        for k, v in [
            ("1", "Додати"),
            ("2", "Пошук за ім'ям"),
            ("3", "Пошук за прізвищем"),
            ("4", "Пошук за повним ім'ям"),
            ("5", "Пошук за телефоном"),
            ("6", "Пошук за містом/штатом"),
            ("7", "Видалити"),
            ("8", "Оновити"),
            ("9", "Вихід")
        ]:
            print(f"{k}. {v}")
        choice = input("Оберіть: ").strip()
        action = menu.get(choice)
        if action:
            action()
        else:
            print("Невірний вибір.")


if __name__ == "__main__":
    main()
