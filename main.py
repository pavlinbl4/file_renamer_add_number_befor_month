import os
import unicodedata


def normalize_text(text):
    """Нормализует Unicode текст для корректного сравнения"""
    return unicodedata.normalize('NFC', text)


def rename_files_with_months(root_dir, dry_run=False):
    """
    Рекурсивно перебирает файлы и добавляет номер месяца перед именем.
    Решает проблему с Unicode нормализацией (буква 'й' и др.).
    """
    # Словарь месяцев в нормализованной форме Unicode
    months_dict = {
        'январь': '01', 'января': '01',
        'февраль': '02', 'февраля': '02',
        'март': '03', 'марта': '03',
        'апрель': '04', 'апреля': '04',
        'май': '05', 'мая': '05',
        'июнь': '06', 'июня': '06',
        'июль': '07', 'июля': '07',
        'август': '08', 'августа': '08',
        'сентябрь': '09', 'сентября': '09',
        'октябрь': '10', 'октября': '10',
        'ноябрь': '11', 'ноября': '11',
        'декабрь': '12', 'декабря': '12'
    }

    # Нормализуем все ключи словаря
    normalized_months = {normalize_text(k.lower()): v for k, v in months_dict.items()}

    for root, dirs, files in os.walk(root_dir):
        for filename in files:
            file_path = os.path.join(root, filename)

            # Нормализуем имя файла для сравнения
            normalized_filename = normalize_text(filename.lower())

            # Ищем месяц в имени файла
            month_number = None
            for month_name, number in normalized_months.items():
                if month_name in normalized_filename:
                    month_number = number
                    break

            if month_number:
                new_filename = f"{month_number}_{filename}"
                new_file_path = os.path.join(root, new_filename)

                if dry_run:
                    print(f"[Тест] Будет переименован: {filename} -> {new_filename}")
                else:
                    try:
                        os.rename(file_path, new_file_path)
                        print(f"✓ Переименован: {filename} -> {new_filename}")
                    except Exception as e:
                        print(f"✗ Ошибка: {filename} -> {e}")


# Альтернативная версия с проверкой разных форм буквы "й"
def rename_files_with_months_alternative(root_dir, dry_run=False):
    """
    Альтернативная версия, которая обрабатывает разные формы написания месяцев.
    """
    # Все возможные варианты написания месяцев
    months_variants = {
        '01': ['январь', 'января'],
        '02': ['февраль', 'февраля'],
        '03': ['март', 'марта'],
        '04': ['апрель', 'апреля'],
        '05': ['май', 'мая'],  # Оба варианта с нормальной буквой 'й'
        '06': ['июнь', 'июня'],
        '07': ['июль', 'июля'],
        '08': ['август', 'августа'],
        '09': ['сентябрь', 'сентября'],
        '10': ['октябрь', 'октября'],
        '11': ['ноябрь', 'ноября'],
        '12': ['декабрь', 'декабря']
    }

    for root, dirs, files in os.walk(root_dir):
        for filename in files:
            file_path = os.path.join(root, filename)
            filename_lower = filename.lower()

            # Ищем любой месяц в имени файла
            month_number = None
            for number, variants in months_variants.items():
                for variant in variants:
                    if variant in filename_lower:
                        month_number = number
                        break
                if month_number:
                    break

            if month_number:
                new_filename = f"{month_number}_{filename}"
                new_file_path = os.path.join(root, new_filename)

                if dry_run:
                    print(f"[Тест] Будет переименован: {filename} -> {new_filename}")
                else:
                    try:
                        os.rename(file_path, new_file_path)
                        print(f"✓ Переименован: {filename} -> {new_filename}")
                    except Exception as e:
                        print(f"✗ Ошибка: {filename} -> {e}")


# Простая версия с отладкой
def rename_files_with_debug(root_dir, dry_run=False):
    """
    Версия с отладочной информацией для диагностики проблемы.
    """
    months_dict = {
        'май': '05', 'мая': '05',
        'январь': '01', 'января': '01',
        'февраль': '02', 'февраля': '02',
        # ... остальные месяцы
    }

    for root, dirs, files in os.walk(root_dir):
        for filename in files:
            file_path = os.path.join(root, filename)
            filename_lower = filename.lower()

            print(f"Проверяем файл: {filename}")
            print(f"В нижнем регистре: {filename_lower}")
            print(f"Содержит 'май': {'май' in filename_lower}")
            print(f"Содержит 'мая': {'мая' in filename_lower}")

            # Проверяем каждый символ
            for i, char in enumerate(filename_lower):
                print(f"Символ {i}: '{char}' (код: {ord(char)})")

            month_number = None
            for month_name, number in months_dict.items():
                if month_name in filename_lower:
                    month_number = number
                    print(f"Найден месяц: {month_name} -> {number}")
                    break

            if month_number:
                new_filename = f"{month_number}_{filename}"
                new_file_path = os.path.join(root, new_filename)

                if dry_run:
                    print(f"[Тест] Будет переименован: {filename} -> {new_filename}")
                else:
                    try:
                        os.rename(file_path, new_file_path)
                        print(f"✓ Переименован: {filename} -> {new_filename}")
                    except Exception as e:
                        print(f"✗ Ошибка: {filename} -> {e}")

            print("-" * 50)


# Пример использования
if __name__ == "__main__":
    directory_path = "/Users/evgeniy/Downloads"

    # Сначала запустите отладочную версию
    print("=== ОТЛАДКА ===")
    rename_files_with_debug(directory_path, dry_run=True)

    # Затем основную версию
    # print("\n=== ОСНОВНАЯ ВЕРСИЯ ===")
    # rename_files_with_months(directory_path, dry_run=False)

    # Или альтернативную
    print("\n=== АЛЬТЕРНАТИВНАЯ ВЕРСИЯ ===")
    rename_files_with_months_alternative(directory_path, dry_run=False)