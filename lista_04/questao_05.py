import numpy as np


def modqrgrsch(A):
    """Decomposicao QR por Gram-Schmidt modificado (FORD, Algorithm 14.3).

    Fatora A (m x n) em A = Q @ R, onde Q (m x n) tem colunas ortonormais
    e R (n x n) e triangular superior.
    """
    A = np.asarray(A, dtype=float)
    m, n = A.shape
    Q = np.zeros((m, n), dtype=float)
    R = np.zeros((n, n), dtype=float)

    for i in range(n):
        Q[:, i] = A[:, i]
        for j in range(i):
            R[j, i] = np.dot(Q[:, j], Q[:, i])
            Q[:, i] = Q[:, i] - R[j, i] * Q[:, j]
        R[i, i] = np.linalg.norm(Q[:, i])
        Q[:, i] = Q[:, i] / R[i, i]

    return Q, R


if __name__ == "__main__":
    np.set_printoptions(precision=6, suppress=True, linewidth=120)

    # Matriz do Exercicio 14.15 [FORD]
    A = np.array([
        [1, 9, 0, 5, 3, 2],
        [-6, 3, 8, 2, -8, 0],
        [3, 15, 23, 2, 1, 7],
        [3, 57, 35, 1, 7, 9],
        [3, 5, 6, 15, 55, 2],
        [33, 7, 5, 3, 5, 7],
    ], dtype=float)

    Q_mgs, R_mgs = modqrgrsch(A)
    Q_np, R_np = np.linalg.qr(A)

    print("=== Base ortonormal (colunas de Q) - Gram-Schmidt Modificado ===")
    print("Q_mgs =\n", Q_mgs)
    print("\nR_mgs =\n", R_mgs)

    print("\n=== Decomposicao QR - numpy.linalg.qr (sem ajuste de sinal) ===")
    print("Q_np =\n", Q_np)
    print("\nR_np =\n", R_np)

    # Alinha sinais de Q_np e R_np para que diag(R_np) > 0
    sinais = np.where(np.diag(R_np) < 0, -1.0, 1.0)
    Q_np_al = Q_np * sinais
    R_np_al = (R_np.T * sinais).T

    I = np.eye(A.shape[1])
    err_rec_mgs = np.linalg.norm(A - Q_mgs @ R_mgs, np.inf)
    err_rec_np = np.linalg.norm(A - Q_np @ R_np, np.inf)
    err_ort_mgs = np.linalg.norm(Q_mgs.T @ Q_mgs - I, np.inf)
    err_ort_np = np.linalg.norm(Q_np.T @ Q_np - I, np.inf)
    diff_Q = np.linalg.norm(Q_mgs - Q_np_al, np.inf)
    diff_R = np.linalg.norm(R_mgs - R_np_al, np.inf)

    print("\n=== Comparacao de precisao ===")
    print(f"||A - Q_mgs @ R_mgs||_inf      = {err_rec_mgs:.2e}")
    print(f"||A - Q_np @ R_np||_inf        = {err_rec_np:.2e}")
    print(f"||Q_mgs.T @ Q_mgs - I||_inf    = {err_ort_mgs:.2e}")
    print(f"||Q_np.T @ Q_np - I||_inf      = {err_ort_np:.2e}")
    print(f"Sinais ajustados na diag(R_np) = {sinais.astype(int)}")
    print(f"||Q_mgs - Q_np_alinhado||_inf  = {diff_Q:.2e}")
    print(f"||R_mgs - R_np_alinhado||_inf  = {diff_R:.2e}")
