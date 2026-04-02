from googletrans import Translator

translator = Translator()

def process_time(hours, minutes):
    """Перевіряє час, конвертує у 12-годинний формат та визначає половину доби."""
    try:
        h = int(hours)
        m = int(minutes)
    except ValueError:
        return False, None, None

    if not (0 <= h <= 23 and 0 <= m <= 59):
        return False, None, None

    period = "am" if h < 12 else "pm"
    period_name = "Час до обіду" if period == "am" else "Час після обіду"

    h_12 = h % 12
    if h_12 == 0:
        h_12 = 12

    time_12 = f"{h_12}:{m:02d} {period}"
    return True, time_12, period_name

def trans_text(text, lang="uk"):
    """Перекладає текст на вказану мову. За замовчуванням - українська."""
    if lang == "uk":
        return text
    try:
        res = translator.translate(text, src='uk', dest=lang)
        return res.text
    except Exception:
        return text