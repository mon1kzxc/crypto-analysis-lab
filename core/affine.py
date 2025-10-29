from math import gcd
from .alphabet import M, text_to_indices, indices_to_text

def modinv(a: int, m: int) -> int | None:
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def is_valid_a(a: int) -> bool:
    return gcd(a, M) == 1

def decrypt(ciphertext: str, a: int, b: int) -> str | None:
    if not is_valid_a(a):
        return None
    a_inv = modinv(a, M)
    if a_inv is None:
        return None
    y_vals = text_to_indices(ciphertext)
    x_vals = [(a_inv * (y - b)) % M for y in y_vals]
    return indices_to_text(x_vals)

def cryptanalysis(ciphertext: str, top_n: int = 10) -> list[tuple[int, int, str]]:
    COMMON = "ОЕАИНТСРВЛКМДПУЯЫЬГЗБЧЙХЖШЮЦЩЭФЪ"
    common_set = set(COMMON[:8]) 

    candidates = []
    for a in range(1, M):
        if not is_valid_a(a):
            continue
        for b in range(M):
            pt = decrypt(ciphertext, a, b)
            if pt is None:
                continue
            score = sum(1 for c in pt if c in common_set)
            candidates.append((score, a, b, pt))
    
    candidates.sort(key=lambda x: x[0], reverse=True)
    return candidates[:top_n]