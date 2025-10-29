ALPHABET = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
M = len(ALPHABET)  # 32

def char_to_index(c: str) -> int:
    if c not in ALPHABET:
        raise ValueError(f"Символ '{c}' отсутствует в алфавите")
    return ALPHABET.index(c)

def index_to_char(i: int) -> str:
    return ALPHABET[i % M]

def text_to_indices(text: str) -> list[int]:
    return [char_to_index(c) for c in text]

def indices_to_text(indices: list[int]) -> str:
    return ''.join(index_to_char(i) for i in indices)