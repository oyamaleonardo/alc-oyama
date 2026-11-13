import numpy as np


# (a) Funcao usando np.diag que constroi a matriz bidiagonal de Wilkinson n x n
def wilkinson_bidiagonal(n):
    return np.diag(np.arange(n, 0, -1, dtype=float)) + np.diag(np.full(n - 1, n, dtype=float), k=1)


if __name__ == "__main__":
    # (b) Numero de condicionamento para ordens n = 1 a 15 e grafico (em escala log10 no terminal)
    print("=== (b) Numero de condicionamento (ordens 1 a 15) ===")
    ordens = range(1, 16)
    conds = [np.linalg.cond(wilkinson_bidiagonal(n)) for n in ordens]

    max_log = np.log10(max(conds))
    for n, c in zip(ordens, conds):
        bar_len = int((np.log10(c) / max_log) * 40) if max_log > 0 else 0
        print(f"n = {n:2d} | cond(A) = {c:12.4f} | {'#' * bar_len}")

    print("\nConclusao (b): O numero de condicionamento cresce exponencialmente com a ordem n,")
    print("tornando a matriz rapidamente mal-condicionada mesmo para dimensoes moderadas.\n")

    # (c) Autovalores da matriz 20 x 20 original e perturbada em A(20, 1) por 10^-10
    print("=== (c) Autovalores da matriz 20 x 20 ===")
    A = wilkinson_bidiagonal(20)
    eig_A = np.linalg.eigvals(A)
    print("Autovalores de A (sem perturbacao):")
    print(eig_A)

    A_pert = A.copy()
    A_pert[19, 0] += 1e-10  # Posicao (20, 1) em indexacao 1-based equivale a [19, 0] em Python
    eig_A_pert = np.linalg.eigvals(A_pert)

    print("\nAutovalores de A apos perturbar A(20, 1) em 10^-10:")
    for idx, val in enumerate(eig_A_pert, start=1):
        print(f"  lambda_{idx:2d} = {val.real:10.6f} {val.imag:+10.6f}j")

    print("\nComentario (c): Uma perturbacao minuscula de 10^-10 na entrada A(20, 1) altera")
    print("drasticamente os autovalores (varios deixam de ser reais e passam a ter partes")
    print("imaginarias significativas), demonstrando que o problema de autovalores e")
    print("severamente mal-condicionado mesmo com autovalores bem separados (20, 19, ..., 1).")
