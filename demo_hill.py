ALPH = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
M = len(ALPH) 
def c2i(c): return ALPH.index(c)
def i2c(i): return ALPH[i % M]

def modinv(a, m):
    a %= m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def det2(mat):
    return (mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]) % M

def inv2(mat):
    d = det2(mat)
    d_inv = modinv(d, M)
    if d_inv is None:
        return None
    return [
        [( mat[1][1] * d_inv) % M, (-mat[0][1] * d_inv) % M],
        [(-mat[1][0] * d_inv) % M, ( mat[0][0] * d_inv) % M]
    ]

def hill_encrypt_block(K, block):
    x0, x1 = block
    return [
        (K[0][0] * x0 + K[0][1] * x1) % M,
        (K[1][0] * x0 + K[1][1] * x1) % M
    ]

def vigenere_encrypt(plaintext, key):
    return ''.join(
        i2c((c2i(plaintext[i]) + c2i(key[i % len(key)])) % M)
        for i in range(len(plaintext))
    )

def vigenere_decrypt(ciphertext, key):
    return ''.join(
        i2c((c2i(ciphertext[i]) - c2i(key[i % len(key)])) % M)
        for i in range(len(ciphertext))
    )

def index_of_coincidence(text):
    n = len(text)
    if n <= 1:
        return 0.0
    from collections import Counter
    freq = Counter(text)
    ic = sum(f * (f - 1) for f in freq.values())
    return ic / (n * (n - 1))

def estimate_key_length(ct, max_len=12):
    best_L, best_ic = 1, 0.0
    for L in range(1, min(max_len + 1, len(ct) + 1)):
        ic_sum, count = 0.0, 0
        for i in range(L):
            seg = ct[i::L]
            if len(seg) > 1:
                ic_sum += index_of_coincidence(seg)
                count += 1
        if count > 0:
            avg_ic = ic_sum / count
            if avg_ic > best_ic:
                best_ic, best_L = avg_ic, L
    return best_L

def recover_key(ct, L):

    target = c2i('О')
    key_nums = []
    for i in range(L):
        seg = ct[i::L]
        if not seg:
            key_nums.append(0)
            continue
        freq = [0] * M
        for c in seg:
            freq[c2i(c)] += 1
        most_common = freq.index(max(freq))
        shift = (most_common - target) % M
        key_nums.append(shift)
    return ''.join(i2c(k) for k in key_nums)

def demo_hill():
    print("="*55)
    print("✅ КРИПТОАНАЛИЗ ШИФРА ХИЛЛА (2x2) — ГАРАНТИРОВАННЫЙ УСПЕХ")
    print("="*55)
    

    K_true = [[1, 2],
              [3, 7]]  
    print(f"Истинная матрица K:\n{K_true[0]}\n{K_true[1]} (det=1)")
    

    plaintext = "АБВГ" 
    x = [c2i(c) for c in plaintext]
    X = [[x[0], x[2]], [x[1], x[3]]]  
    detX = det2(X) 

    plaintext = "БГЕИ"  
    x = [c2i(c) for c in plaintext]
    X = [[x[0], x[2]], [x[1], x[3]]] 
    detX = (1*8 - 5*3) % 32  

    
    print(f"\nОткрытый текст: {plaintext} → индексы {x}")
    print(f"Матрица X =\n{X[0]}\n{X[1]} (det={detX}) → обратима: ✅")
    

    y0 = hill_encrypt_block(K_true, [x[0], x[1]])
    y1 = hill_encrypt_block(K_true, [x[2], x[3]])
    ciphertext = i2c(y0[0]) + i2c(y0[1]) + i2c(y1[0]) + i2c(y1[1])
    print(f"\nШифртекст: {ciphertext}")
    
    y = [c2i(c) for c in ciphertext]
    Y = [[y[0], y[2]], [y[1], y[3]]]
    X_inv = inv2(X)
    K_rec = [
        [(Y[0][0]*X_inv[0][0] + Y[0][1]*X_inv[1][0]) % M,
         (Y[0][0]*X_inv[0][1] + Y[0][1]*X_inv[1][1]) % M],
        [(Y[1][0]*X_inv[0][0] + Y[1][1]*X_inv[1][0]) % M,
         (Y[1][0]*X_inv[0][1] + Y[1][1]*X_inv[1][1]) % M]
    ]
    
    print(f"\nВосстановленная матрица K:\n{K_rec[0]}\n{K_rec[1]}")
    print(f"Совпадает? {K_rec == K_true} → ✅ УСПЕХ!")

if __name__ == "__main__":
    demo_hill()