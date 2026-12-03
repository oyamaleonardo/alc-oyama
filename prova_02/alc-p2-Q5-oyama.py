import numpy as np


def imagem_espelhada(v, a, b):
    # Converte os tres argumentos em vetores coluna (n x 1) de numeros reais
    v = np.array(v, dtype=float).reshape(-1, 1)
    a = np.array(a, dtype=float).reshape(-1, 1)
    b = np.array(b, dtype=float).reshape(-1, 1)

    # Os tres vetores precisam ter a mesma dimensao n
    if not (len(v) == len(a) == len(b)):
        raise ValueError("Os tres vetores devem ter a mesma dimensao n.")

    if not (np.all(np.isfinite(v)) and np.all(np.isfinite(a))
            and np.all(np.isfinite(b))):
        raise ValueError("Os vetores nao podem conter valores infinitos ou NaN.")

    # A = [a b]: matriz n x 2 cujas colunas geram o plano do espelho
    A = np.hstack((a, b))

    # a e b precisam ser linearmente independentes para gerarem um plano
    if np.linalg.matrix_rank(A) < 2:
        raise ValueError("Os vetores a e b devem ser linearmente independentes "
                         "para gerarem um plano.")

    # Base ortonormal do plano: colunas de Q (decomposicao QR de A)
    Q, _ = np.linalg.qr(A)

    # Projecao ortogonal de v sobre o plano: p = Q Q^T v
    p = Q @ (Q.T @ v)

    # Imagem espelhada: mantem a componente no plano (p) e inverte a
    # componente perpendicular (v - p)
    #   v' = p - (v - p) = 2p - v
    return 2 * p - v


if __name__ == "__main__":
    # Exemplo 1 (3D): espelho no plano xy, gerado por e1 e e2
    v = np.array([[1.0], [2.0], [3.0]])
    a = np.array([[1.0], [0.0], [0.0]])
    b = np.array([[0.0], [1.0], [0.0]])
    print("Exemplo 1 - v' =")
    print(imagem_espelhada(v, a, b))   # esperado: [1, 2, -3]

    # Exemplo 2 (3D): espelho no plano x + y + z = 0
    v = np.array([[1.0], [1.0], [1.0]])
    a = np.array([[1.0], [-1.0], [0.0]])
    b = np.array([[0.0], [1.0], [-1.0]])
    print("Exemplo 2 - v' =")
    print(imagem_espelhada(v, a, b))   # esperado: [-1, -1, -1]

    # Exemplo 3 (4D): espelho no plano gerado por e1 e e2
    v = np.array([[1.0], [2.0], [3.0], [4.0]])
    a = np.array([[1.0], [0.0], [0.0], [0.0]])
    b = np.array([[1.0], [1.0], [0.0], [0.0]])
    print("Exemplo 3 - v' =")
    print(imagem_espelhada(v, a, b))   # esperado: [1, 2, -3, -4]
