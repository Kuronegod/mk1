import json
import os
import sys
from boiko_module import process_time, trans_text

DATA_FILE = "MyData.json"

def main():
    # 1. Спроба прочитати дані з файлу
    has_data = False
    data = {}
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if "h" in data and "m" in data and "lang" in data:
                    has_data = True
        except:
            pass

    # 2. Якщо файлу немає
    if not has_data:
        time_str = input("Введіть час (год хв): ")
        lang = input("Введіть мову інтерфейсу: ").strip().lower()

        parts = time_str.split()
        h = parts[0] if len(parts) > 0 else ""
        m = parts[1] if len(parts) > 1 else ""

        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump({"h": h, "m": m, "lang": lang}, f, ensure_ascii=False, indent=4)

        print(f"Дані збережено в файл {DATA_FILE}")
        sys.exit()

    # 3. Якщо дані є, читаємо та обробляємо
    h = data["h"]
    m = data["m"]
    lang = data["lang"]

    # Словник з правильними назвами мов
    valid_langs = {'uk': 'Українська', 'en': 'Англійська', 'pl': 'Польська', 'de': 'Німецька', 'fr': 'Французька'} 
    if lang not in valid_langs:
        lang = 'uk'

    # ТЕПЕР ЛОГІКА ПРАВИЛЬНА: беремо назву поточної мови і перекладаємо її
    current_lang_name = valid_langs[lang]
    lang_name = trans_text(current_lang_name, lang) if lang != 'uk' else current_lang_name
    
    lbl_lang = trans_text("Мова:", lang)
    lbl_time = trans_text("Час (год хв):", lang)
    lbl_error = trans_text("Некоректний час!", lang)

    print(f"{lbl_lang} {lang_name.capitalize()}")
    print(f"{lbl_time} {h} {m}")

    is_valid, time_12, period_name = process_time(h, m)

    if not is_valid:
        print(lbl_error)
    else:
        print(time_12)
        print(trans_text(period_name, lang))

    os.remove(DATA_FILE)

if __name__ == "__main__":
    main()