# core/hill.py

from .alphabet import M, text_to_indices, indices_to_text
from .affine import modinv

def det2(mat: list[list[int]]) -> int:
    return (mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]) % M

def inv_matrix2(mat: list[list[int]]) -> list[list[int]] | None:
    d = det2(mat)
    d_inv = modinv(d, M)
    if d_inv is None:
        return None
    return [
        [( mat[1][1] * d_inv) % M, (-mat[0][1] * d_inv) % M],
        [(-mat[1][0] * d_inv) % M, ( mat[0][0] * d_inv) % M]
    ]

def multiply2x2_vec(K: list[list[int]], v: list[int]) -> list[int]:
    return [
        (K[0][0] * v[0] + K[0][1] * v[1]) % M,
        (K[1][0] * v[0] + K[1][1] * v[1]) % M
    ]

def cryptanalysis(known_plaintext: str, known_ciphertext: str) -> dict:
    if len(known_plaintext) != 4 or len(known_ciphertext) != 4:
        raise ValueError("Для атаки на Hill 2x2 требуется 4 символа ОТ и 4 символа ШТ")
    
    x = text_to_indices(known_plaintext)
    y = text_to_indices(known_ciphertext)

    X = [[x[0], x[2]], [x[1], x[3]]]
    Y = [[y[0], y[2]], [y[1], y[3]]]

    X_inv = inv_matrix2(X)
    if X_inv is None:
        return {
            "success": False,
            "error": "Матрица из открытого текста необратима по модулю 32. Выберите другой фрагмент."
        }

    # K = Y * X^{-1}
    K = [
        [(Y[0][0]*X_inv[0][0] + Y[0][1]*X_inv[1][0]) % M,
         (Y[0][0]*X_inv[0][1] + Y[0][1]*X_inv[1][1]) % M],
        [(Y[1][0]*X_inv[0][0] + Y[1][1]*X_inv[1][0]) % M,
         (Y[1][0]*X_inv[0][1] + Y[1][1]*X_inv[1][1]) % M]
    ]

    return {
        "success": True,
        "key_matrix": K
    }