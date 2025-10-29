
from core.affine import cryptanalysis as affine_ca
from core.hill import cryptanalysis as hill_ca
from core.vigenere import cryptanalysis as vigenere_ca
from utils import validate_russian_text

def main():
    print("=== Лабораторная работа: Криптоанализ классических шифров ===\n")

    AFFINE_CIPHERTEXT = "ЖОПЭНР"
    HILL_PLAINTEXT   = "ГЛЕБ"
    HILL_CIPHERTEXT  = "МЕПГ"
    VIGENERE_CIPHERTEXT = "ЕНЕИПВ"

    print("1. Криптоанализ аффинного шифра")
    ct1 = validate_russian_text(AFFINE_CIPHERTEXT)
    results = affine_ca(ct1, top_n=5)
    print(f"{'Score':<6} {'a':<3} {'b':<3} {'Расшифровка'}")
    print("-" * 40)
    for score, a, b, pt in results:
        print(f"{score:<6} {a:<3} {b:<3} {pt}")
    print()

    print("2. Криптоанализ шифра Хилла (2x2)")
    try:
        pt2 = validate_russian_text(HILL_PLAINTEXT)
        ct2 = validate_russian_text(HILL_CIPHERTEXT)
        res = hill_ca(pt2, ct2)
        if res["success"]:
            K = res["key_matrix"]
            print("Ключевая матрица восстановлена:")
            for row in K:
                print(row)
        else:
            print("Не удалось восстановить ключ:", res["error"])
    except Exception as e:
        print("Ошибка:", e)
    print()

    print("3. Криптоанализ шифра Виженера")
    ct3 = validate_russian_text(VIGENERE_CIPHERTEXT)
    res = vigenere_ca(ct3, max_key_len=8)
    print(f"Оценка длины ключа: {res['key_length']}")
    print(f"Восстановленный ключ: {res['key']}")
    print(f"Расшифровка: {res['plaintext']}")
    print()

    print("Примечание: на коротких текстах криптоанализ может быть неточным.")
    print("Для надёжных результатов требуется длина ≥ 20–30 символов.")

if __name__ == "__main__":
    main()