from collections import Counter
from .alphabet import M, text_to_indices, indices_to_text

def index_of_coincidence(text: str) -> float:
    n = len(text)
    if n <= 1:
        return 0.0
    freq = Counter(text)
    ic = sum(f * (f - 1) for f in freq.values())
    return ic / (n * (n - 1))

def estimate_key_length(ciphertext: str, max_len: int = 12) -> int:
    best_len = 1
    best_ic = 0.0
    for L in range(1, min(max_len + 1, len(ciphertext) + 1)):
        total_ic = 0.0
        count = 0
        for i in range(L):
            segment = ciphertext[i::L]
            if len(segment) > 1:
                total_ic += index_of_coincidence(segment)
                count += 1
        if count == 0:
            avg_ic = 0.0
        else:
            avg_ic = total_ic / count
        if avg_ic > best_ic:
            best_ic = avg_ic
            best_len = L
    return best_len

def recover_key_from_segment(segment: str) -> int:
    freq = [0] * M
    for c in segment:
        if c in "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ":
            idx = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ".index(c)
            freq[idx] += 1
    most_common = freq.index(max(freq))
    target = 14 
    return (most_common - target) % M

def cryptanalysis(ciphertext: str, max_key_len: int = 12) -> dict:
    L = estimate_key_length(ciphertext, max_key_len)
    key_nums = []
    for i in range(L):
        segment = ciphertext[i::L]
        if segment:
            k = recover_key_from_segment(segment)
            key_nums.append(k)
        else:
            key_nums.append(0)
    
    key = indices_to_text(key_nums)

    plaintext = ""
    for i, c in enumerate(ciphertext):
        if c in "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ":
            k = key_nums[i % L]
            y = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ".index(c)
            x = (y - k) % M
            plaintext += "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"[x]
        else:
            plaintext += c

    return {
        "key_length": L,
        "key": key,
        "plaintext": plaintext
    }