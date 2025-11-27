import csv
import os

#  КОНСТАНТИ
INPUT_FILENAME = "Inflation_Data.csv"
OUTPUT_FILENAME = "Inflation_Comparison_Result.csv"
YEARS_TO_PROCESS = [str(y) for y in range(2010, 2020)]  # Роки від 2010 до 2019

# Список країн та індикатор, які нас цікавлять
TARGET_COUNTRIES = ["United States", "Ukraine"]
TARGET_INDICATOR = "Inflation, consumer prices (annual %)"


def process_inflation_data():
    """
    Основна функція для обробки, фільтрації та порівняння даних про інфляцію.
    """
    filtered_data = {}

    # 1. Читання вхідного CSV-файлу з обробкою помилок
    print(f" 1. Зчитування файлу: {INPUT_FILENAME} ")

    try:
        # Використовуємо 'utf-8' для більшості CSV, якщо не працює, спробуйте 'latin-1'
        with open(INPUT_FILENAME, mode='r', newline='', encoding='utf-8') as infile:
            reader = csv.reader(infile)

            # Читаємо заголовок (рядки 1-4 можуть бути метаданими у файлах Світового банку)
            header = None
            # Пропускаємо перші 4 рядки, які зазвичай містять метадані
            for _ in range(4):
                next(reader)

                # Рядок 5 є фактичним заголовком (роки)
            header = next(reader)
            print(f"Знайдено заголовок: {header[:4]}... та роки.")

            # Обробка даних
            for row in reader:
                # 0: Country Name, 1: Country Code, 2: Indicator Name, 3: Indicator Code
                country_name = row[0].strip()
                indicator_name = row[2].strip()

                # Фільтрація за країною та індикатором
                if country_name in TARGET_COUNTRIES and indicator_name == TARGET_INDICATOR:
                    print(f" -> Знайдено дані для: {country_name}")

                    # Збираємо дані за потрібні роки
                    country_data = {}

                    for i, year_str in enumerate(header[4:]):  # Починаємо з 5-го стовпця (після кодів)
                        year = year_str.strip()
                        if year in YEARS_TO_PROCESS:
                            try:
                                # Конвертуємо значення інфляції у float (або залишаємо None, якщо порожнє)
                                value = float(row[i + 4]) if row[i + 4] else None
                                country_data[year] = value
                            except ValueError:
                                # Обробка випадків, коли дані не є числовими
                                country_data[year] = None

                    # Зберігаємо відфільтровані дані
                    filtered_data[country_name] = country_data

            # Виведення вмісту відфільтрованих даних
            print("\n 2. Вміст відфільтрованих даних (для обробки)")
            for country, data in filtered_data.items():
                print(f"Країна: {country}")
                for year, value in data.items():
                    print(f"  {year}: {value if value is not None else 'N/A'}%")

    except FileNotFoundError:
        print(f"\nПОМИЛКА: Файл '{INPUT_FILENAME}' не знайдено.")
        print("Переконайтеся, що ви завантажили його з World Bank DataBank і помістили в ту саму папку, що і скрипт.")
        return
    except Exception as e:
        print(f"\nВИНИКЛА НЕОЧІКУВАНА ПОМИЛКА під час читання файлу: {e}")
        return

    # 3. Виконання порівняння та підготовка результатів
    print("\n 3. Виконання порівняння ")

    # Визначаємо, які дві країни ми порівнюємо
    country_a = TARGET_COUNTRIES[0]  # United States
    country_b = TARGET_COUNTRIES[1]  # Ukraine

    # Підготовка рядків для нового CSV-файлу
    output_rows = [
        ["Рік", f"{country_a} (%)", f"{country_b} (%)", "Порівняння (A > B)"]
    ]

    data_a = filtered_data.get(country_a, {})
    data_b = filtered_data.get(country_b, {})

    for year in YEARS_TO_PROCESS:
        val_a = data_a.get(year)
        val_b = data_b.get(year)

        comparison_result = ""

        if val_a is not None and val_b is not None:
            if val_a > val_b:
                comparison_result = f"{country_a} вища"
            elif val_b > val_a:
                comparison_result = f"{country_b} вища"
            else:
                comparison_result = "Рівні"
        else:
            comparison_result = "Дані відсутні"

        output_rows.append([
            year,
            f"{val_a:.2f}" if val_a is not None else "N/A",
            f"{val_b:.2f}" if val_b is not None else "N/A",
            comparison_result
        ])

    # 4. Запис результатів у новий CSV-файл
    print(f"\n 4. Запис результатів у файл: {OUTPUT_FILENAME} ")
    try:
        with open(OUTPUT_FILENAME, mode='w', newline='', encoding='utf-8') as outfile:
            writer = csv.writer(outfile)
            writer.writerows(output_rows)
        print(f"Успішно записано {len(output_rows) - 1} порівнянь у {OUTPUT_FILENAME}.")
        print("Відкрийте файл, щоб побачити деталі.")
    except Exception as e:
        print(f"ВИНИКЛА ПОМИЛКА під час запису файлу: {e}")


#  ЗАПУСК ПРОГРАМИ
if __name__ == "__main__":
    process_inflation_data()