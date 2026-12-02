"""exp01: N(z) como polinomios exactos en t (coeficientes enteros).
V = 1 + t x V(x^2) V(x);  N(z) = sum_{a = z mod 2, a <= z} v_a N((z-a)/2), N(0) = 1.
Chequea: (i) Q*P = 1 (fibbinario); (ii) ¿N(2^k) - N(z) >= 0 coeficiente a coeficiente para z <= 2^k?"""
import sys
Z = int(sys.argv[1]) if len(sys.argv) > 1 else 256
D = Z + 2  # grado máximo en t que guardamos (exacto: deg v_a <= a)

def add(p, q, s=1):
    r = p[:] + [0] * max(0, len(q) - len(p))
    for i, c in enumerate(q):
        r[i] += s * c
    return r

def mul(p, q):
    if not p or not q: return []
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] += a * b
    return r

def trim(p):
    while p and p[-1] == 0: p.pop()
    return p

# v_a: V = 1 + t x W(x), W = V(x^2) V(x). Coeficiente: v_a = t * w_{a-1}, w_m = sum_{2i + j = m} v_i v_j
v = [[1]]
for a in range(1, Z + 1):
    m = a - 1
    w = []
    for i in range(0, m // 2 + 1):
        w = add(w, mul(v[i], v[m - 2 * i]))
    v.append(trim([0] + w))
N = [[1]]
for z in range(1, Z + 1):
    s = []
    for a in range(z % 2, z + 1, 2):
        s = add(s, mul(v[a], N[(z - a) // 2]))
    N.append(trim(s))
bad = []
k = 1
for z in range(1, Z + 1):
    while 2 ** k < z: k += 1
    if 2 ** k > Z: break
    d = add(N[2 ** k], N[z], -1)
    if any(c < 0 for c in d):
        bad.append(z)
print("Z =", Z, "; z con N(2^k) - N(z) con algún coef < 0 (z <= 2^k):", bad[:20], "total", len(bad))
for k in range(0, 9):
    if 2 ** k <= Z: print("N(2^%d) =" % k, N[2 ** k][:12], "... grado", len(N[2 ** k]) - 1)
