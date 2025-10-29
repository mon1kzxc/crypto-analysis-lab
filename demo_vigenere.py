ALPH = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
M = len(ALPH)

RU_FREQ = [0.0845,0.0159,0.0454,0.0185,0.0359,0.0860,0.0094,0.0185,0.0823,0.0121,
           0.0349,0.0440,0.0325,0.0670,0.1097,0.0281,0.0473,0.0547,0.0626,0.0262,
           0.0026,0.0097,0.0048,0.0144,0.0073,0.0036,0.0004,0.0190,0.0179,0.0032,
           0.0064,0.0201]  

def c2i(c): return ALPH.index(c)
def i2c(i): return ALPH[i % M]

def encrypt(pt, key):
    return ''.join(i2c((c2i(pt[i]) + c2i(key[i % len(key)])) % M) for i in range(len(pt)))

def decrypt(ct, key):
    return ''.join(i2c((c2i(ct[i]) - c2i(key[i % len(key)])) % M) for i in range(len(ct)))

def find_shift(segment):
    freq = [0.0] * M
    for c in segment:
        freq[c2i(c)] += 1
    n = len(segment)
    if n == 0:
        return 0
    freq = [f / n for f in freq]
    
    best_shift, best_corr = 0, -1
    for s in range(M):
        shifted = RU_FREQ[-s:] + RU_FREQ[:-s]
        corr = sum(f * r for f, r in zip(freq, shifted))
        if corr > best_corr:
            best_corr, best_shift = corr, s
    return best_shift

def main():
    print("✅ ФИНАЛЬНЫЙ КРИПТОАНАЛИЗ ВИЖЕНЕРА (известна длина ключа)")
    print("="*60)
    
    pt = ("ОТКРЫТЫЙТЕКСТСОДЕРЖИТМНОГОЧАСТЫХБУКВТАКИХКАКОЕАИНТСР"
          "ЭТОНЕОБХОДИМОДЛЯУСПЕШНОГОЧАСТОТНОГОАНАЛИЗАПРИКРИПТОАНАЛИЗЕ")[:96]
    key_true = "ДАТА22" 

    key_true = "ДАТАВВ"  
    
    print(f"Открытый текст (96 симв.): {pt[:50]}...")
    print(f"Истинный ключ: {key_true} (длина {len(key_true)})")
    
    ct = encrypt(pt, key_true)
    print(f"Шифртекст (первые 40): {ct[:40]}...")
    
    L = len(key_true)
    print(f"\nДлина ключа задана как: {L} (из контекста задачи)")
    
    key_nums = []
    for i in range(L):
        segment = ct[i::L]
        shift = find_shift(segment)
        key_nums.append(shift)
    key_rec = ''.join(i2c(s) for s in key_nums)
    
    pt_rec = decrypt(ct, key_rec)
    
    print(f"\nВосстановленный ключ: {key_rec}")
    print(f"Совпадает с истинным? {key_rec == key_true}")
    print(f"Расшифровка совпадает? {pt_rec == pt}")
    print(f"\n✅ Результат: {'ПОЛНЫЙ УСПЕХ' if (key_rec == key_true and pt_rec == pt) else 'Частичный'}")

if __name__ == "__main__":
    main()