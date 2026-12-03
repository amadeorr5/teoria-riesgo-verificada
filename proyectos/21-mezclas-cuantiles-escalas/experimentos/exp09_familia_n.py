"""R4 (iii) para n ≥ 3, verificación exacta (Fraction) de la familia:
F con densidad α en [0,s), β en [s,1], s = 1/(2(n-1)); λ = (1/(2(n-1)),...,1/(2(n-1)), 1/2); c = n s.
Derecha: P(ΣX = c) ≤ n β (c - s) (algún x_i ∈ [s, c]).
Izquierda: construcción por colas; se chequean masas, capacidades de las cabezas y la diferencia."""
from fractions import Fraction as Fr

def check(n, beta):
    s = Fr(1, 2*(n-1)); alpha = (1 - beta*(1-s))/s
    assert alpha >= beta
    lam = [s]*(n-1) + [Fr(1, 2)]; assert sum(lam) == 1
    sc = [n*l for l in lam]; c = n*s
    head = [k*s for k in sc]; assert sum(head) == c          # las cabezas suman c
    # masa de cola de la componente j en [head_j, c]: Z ∈ [s, c/sc_j], densidad β
    assert all(c/k <= 1 for k in sc)                         # la cola está en el tramo β
    tails = [beta*(c/k - s) for k in sc]
    L = sum(tails)
    # capacidad: densidad usada en la cabeza k = Σ_{j≠k} m_j / head_k ≤ α / sc_k
    cap = all(sum(tails[j] for j in range(n) if j != k)/head[k] <= alpha/sc[k] for k in range(n))
    R = n*beta*(c - s)
    return L, R, cap, L - R, beta*(Fr(n-3, 2) + Fr(1, 2*(n-1)))

for n in range(3, 9):
    s = Fr(1, 2*(n-1)); bmax = 1/(n*(1-s) + s)
    for beta in [bmax, bmax/2]:
        L, R, cap, d, dform = check(n, beta)
        print('n=%d beta=%s  izq=%s  der<=%s  capacidad_ok=%s  dif=%s  (fórmula %s)' % (n, beta, L, R, cap, d, dform))
        assert cap and d > 0 and d == dform
print('n=3, beta=1/3:', check(3, Fr(1, 3))[:3])
