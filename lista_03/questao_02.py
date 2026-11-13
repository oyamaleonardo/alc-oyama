import numpy as np


def crossprod(u, v):
    """Calcula o produto vetorial u x v em R^3 conforme a Definicao 6.4 (Eq. 6.8)."""
    return np.array([
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    ])


if __name__ == "__main__":
    u = np.array([1.0, 2.0, 3.0])
    v = np.array([4.0, 5.0, 6.0])

    u_x_v = crossprod(u, v)
    v_x_u = crossprod(v, u)
    dot_uv_u = np.dot(u_x_v, u)
    dot_vu_v = np.dot(v_x_u, v)

    print(f"u = {u}")
    print(f"v = {v}")
    print(f"u x v = {u_x_v}")
    print(f"v x u = {v_x_u}")
    print(f"<u x v, u> = {dot_uv_u}")
    print(f"<v x u, v> = {dot_vu_v}")
