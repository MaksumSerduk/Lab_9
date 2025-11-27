import json
import os
from statistics import mean

# --- КОНСТАНТИ ---
DATA_FILENAME = "people_data.json"
RESULT_FILENAME = "average_height_result.json"


# --- БАЗОВІ ФУНКЦІЇ ДЛЯ РОБОТИ З JSON ---

def read_json(filename):
    """Читання JSON файлу."""
    if not os.path.exists(filename) or os.path.getsize(filename) == 0:
        return []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print(f"Помилка декодування JSON у файлі {filename}.")
        return []


def write_json(filename, data):
    """Запис JSON у файл."""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


#  ФУНКЦІЇ ДЛЯ ВИКЛИКУ В ДІАЛОГОВОМУ РЕЖИМІ

## 1. Виведення вмісту JSON
def show_content(filename):
    """Виводить на екран вміст JSON файлу."""
    data = read_json(filename)
    if not data:
        print(" Файл порожній або не існує.")
    else:
        print("\nВміст JSON ")
        for i, item in enumerate(data, 1):
            print(f"{i}. Зріст: {item.get('height')} см, Стать: {item.get('gender')}")
        print("------------------")


## 2. Додавання нового запису
def add_record(filename):
    """Додає новий запис (зріст та стать) у JSON файл."""
    data = read_json(filename)

    try:
        height = float(input("Введіть зріст особи (см): "))
        if height <= 0:
            raise ValueError
    except ValueError:
        print(" Некоректне значення зросту. Спробуйте ще раз.")
        return

    gender = input("Введіть стать особи ('чоловік'/'жінка'): ").strip().lower()
    if gender not in ['чоловік', 'жінка']:
        print(" Некоректне значення статі. Використовуйте 'чоловік' або 'жінка'.")
        return

    new_item = {
        "height": height,
        "gender": gender
    }

    data.append(new_item)
    write_json(filename, data)
    print(f" Запис додано: {new_item}")


## 3. Видалення запису
def delete_record(filename):
    """Видаляє запис за номером."""
    data = read_json(filename)
    if not data:
        print(" Файл порожній, нічого видаляти.")
        return

    show_content(filename)
    try:
        index_to_delete = int(input(f"Введіть номер запису для видалення (1 до {len(data)}): ")) - 1

        if 0 <= index_to_delete < len(data):
            deleted_item = data.pop(index_to_delete)
            write_json(filename, data)
            print(f" Запис видалено: Зріст: {deleted_item['height']}, Стать: {deleted_item['gender']}")
        else:
            print(" Невірний номер запису.")
    except ValueError:
        print(" Некоректний ввід. Введіть ціле число.")


## 4. Пошук даних за одним із полів
def search_record(filename):
    """Пошук даних за полем 'height' або 'gender'."""
    data = read_json(filename)
    if not data:
        print(" Файл порожній.")
        return

    print("Поля для пошуку: **height** (зріст), **gender** (стать)")
    field = input("Оберіть поле для пошуку: ").strip().lower()

    if field not in ['height', 'gender']:
        print(" Невірне поле для пошуку.")
        return

    value = input(f"Введіть значення для пошуку по полю '{field}': ").strip()

    results = []

    for item in data:
        if field == "gender" and item.get('gender') == value.lower():
            results.append(item)
        elif field == "height":
            try:
                if item.get('height') == float(value):
                    results.append(item)
            except ValueError:
                pass

    if results:
        print("\n Знайдено:")
        for r in results:
            print(f"  Зріст: {r['height']} см, Стать: {r['gender']}")
    else:
        print(" Нічого не знайдено.")


## 5. Завдання за варіантом: Середній зріст чоловіків
def solve_task(filename, result_filename):
    """Обчислює середній зріст чоловіків та записує результат у новий JSON файл."""
    data = read_json(filename)

    # 1. Фільтруємо дані, залишаючи тільки чоловіків
    male_heights = [item['height'] for item in data if item.get('gender') == 'чоловік']

    if not male_heights:
        avg_height = None
        message = "Немає даних про зріст чоловіків для розрахунку."
        print(f" {message}")
    else:
        # 2. Обчислюємо середній зріст
        avg_height = mean(male_heights)
        message = f"Середній зріст чоловіків: {avg_height:.2f} см."
        print(f" {message}")

    # 3. Формуємо та записуємо результат
    result = {
        "task_description": "Середній зріст чоловіків серед n осіб",
        "average_male_height_cm": f"{avg_height:.2f}" if avg_height is not None else None,
        "number_of_males": len(male_heights)
    }

    write_json(result_filename, result)
    print(f" Результат виконання завдання записано у файл: {result_filename}")


#  ГОЛОВНА ФУНКЦІЯ (ДІАЛОГОВИЙ РЕЖИМ)

def main():
    """Організація роботи програми у діалоговому режимі."""

    # Створення початкового JSON-файлу, якщо він не існує (n=10)
    if not os.path.exists(DATA_FILENAME) or os.path.getsize(DATA_FILENAME) == 0:
        print(f"Створюю початковий файл {DATA_FILENAME} з тестовими даними (n=10)...")
        initial_data = [
            {"height": 180.5, "gender": "чоловік"},
            {"height": 165.0, "gender": "жінка"},
            {"height": 175.0, "gender": "чоловік"},
            {"height": 168.2, "gender": "жінка"},
            {"height": 185.7, "gender": "чоловік"},
            {"height": 160.0, "gender": "жінка"},
            {"height": 190.1, "gender": "чоловік"},
            {"height": 172.5, "gender": "жінка"},
            {"height": 178.0, "gender": "чоловік"},
            {"height": 163.5, "gender": "жінка"}
        ]
        write_json(DATA_FILENAME, initial_data)
        print("Початкові дані створено.")

    while True:
        print("\n\n МЕНЮ ОБРОБКИ JSON ")
        print("1. Показати вміст JSON")
        print("2. Додати запис")
        print("3. Видалити запис")
        print("4. Пошук даних")
        print("5. ВИКОНАННЯ ЗАВДАННЯ: Середній зріст чоловіків")
        print("0. Вихід")

        choice = input("\nВаш вибір (0-5): ").strip()

        if choice == "1":
            show_content(DATA_FILENAME)
        elif choice == "2":
            add_record(DATA_FILENAME)
        elif choice == "3":
            delete_record(DATA_FILENAME)
        elif choice == "4":
            search_record(DATA_FILENAME)
        elif choice == "5":
            solve_task(DATA_FILENAME, RESULT_FILENAME)
        elif choice == "0":
            print("Вихід із програми...")
            break
        else:
            print("Невірний вибір. Спробуйте ще раз (0-5).")


#  ЗАПУСК ПРОГРАМИ
if __name__ == "__main__":
    main()