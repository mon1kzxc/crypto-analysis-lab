# utils.py

def validate_russian_text(text: str) -> str:
    valid = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
    clean = ''.join(c for c in text.upper() if c in valid)
    if not clean:
        raise ValueError("Текст не содержит допустимых символов")
    return clean