import numpy as np
from scipy.linalg import lu


def ludecomp(A):
    """Decomposicao LU com pivoteamento parcial (FORD, Algorithm 11.2).

    Fatora uma matriz quadrada A tal que P @ A = L @ U.
    """
    U = np.array(A, dtype=float, copy=True)
    n = U.shape[0]
    L = np.eye(n, dtype=float)
    P = np.eye(n, dtype=float)

    for i in range(n - 1):
        # Indice do maior elemento em modulo na coluna i (linhas i..n-1)
        k = int(np.argmax(np.abs(U[i:, i])))
        pivotindex = i + k

        if pivotindex != i:
            # Troca linhas i e pivotindex em U (colunas i..n-1)
            U[[i, pivotindex], i:] = U[[pivotindex, i], i:]
            # Troca linhas inteiras em P
            P[[i, pivotindex], :] = P[[pivotindex, i], :]
            # Troca linhas de L apenas nas colunas 0..i-1
            if i > 0:
                L[[i, pivotindex], :i] = L[[pivotindex, i], :i]

        # Calcula os multiplicadores e atualiza a submatriz U[i+1:, i+1:]
        multipliers = U[i + 1:, i] / U[i, i]
        U[i + 1:, i + 1:] -= np.outer(multipliers, U[i, i + 1:])
        U[i + 1:, i] = 0.0
        L[i + 1:, i] = multipliers

    return L, U, P


def comparar_com_scipy(A, nome):
    L, U, P = ludecomp(A)
    P_sp, L_sp, U_sp = lu(A)

    err_ford = np.linalg.norm(P @ A - L @ U, np.inf)
    err_sp = np.linalg.norm(A - P_sp @ L_sp @ U_sp, np.inf)
    err_L = np.linalg.norm(L - L_sp, np.inf)
    err_U = np.linalg.norm(U - U_sp, np.inf)
    err_P = np.linalg.norm(P.T - P_sp, np.inf)

    print(f"=== {nome} ===")
    print("A =\n", A)
    print("\n--- ludecomp (FORD: P @ A = L @ U) ---")
    print("P =\n", P)
    print("L =\n", L)
    print("U =\n", U)
    print(f"||P @ A - L @ U||_inf = {err_ford:.2e}")

    print("\n--- scipy.linalg.lu (SciPy: A = P_sp @ L_sp @ U_sp) ---")
    print("P_sp =\n", P_sp)
    print("L_sp =\n", L_sp)
    print("U_sp =\n", U_sp)
    print(f"||A - P_sp @ L_sp @ U_sp||_inf = {err_sp:.2e}")

    print("\n--- Comparacao ---")
    print(f"P == P_sp?   {np.array_equal(P, P_sp)}")
    print(f"P.T == P_sp? {np.array_equal(P.T, P_sp)}")
    print(f"||L - L_sp||_inf   = {err_L:.2e}")
    print(f"||U - U_sp||_inf   = {err_U:.2e}")
    print(f"||P.T - P_sp||_inf = {err_P:.2e}\n")


if __name__ == "__main__":
    np.set_printoptions(precision=4, suppress=True)

    # Exemplo 1: matriz 3x3 com permutacao de ordem 3 (P != P.T)
    A1 = np.array([
        [2.0, 5.0, 1.0],
        [1.0, 1.0, 4.0],
        [4.0, 2.0, 3.0],
    ])
    comparar_com_scipy(A1, "Exemplo 1: Matriz 3x3 (P != P^T)")

    # Exemplo 2: matriz aleatoria 5x5 (semente fixa)
    rng = np.random.default_rng(42)
    A2 = rng.uniform(-10.0, 10.0, size=(5, 5))
    comparar_com_scipy(A2, "Exemplo 2: Matriz aleatoria 5x5")
