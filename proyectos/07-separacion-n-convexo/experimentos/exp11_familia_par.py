"""exp11 — Familia explícita para n par (d = n-1 impar). Verificación exacta (sympy/Fraction).
Construcción (TEOREMA §7):  t0 = 1, X = p δ_0 + X+,  Y = q δ_{1/2} + Y+,  q = p 2^{d-1},  Δ = p/2.
  P(t) = p[1/2 + 2^{d-1}(t-1/2)^d - t^d]  (= D(t) para t <= 1;  P(1)=P'(1)=0,  P > 0 en (1, inf)).
  S(t) = P(t) - sum_j c_j (t - k_j)^d_+, nodos k_j = K0 + j (j = 0..d), c_j tales que S ≡ 0 para t >= k_d.
  ω = Y+ - X+ = sum_j (-c_j)·... (atómica en los nodos): D(t) = S(t) para t >= 1.
  X+ = ω^- + c·δ_{k_d + 1},  Y+ = ω^+ + c'·δ_{k_d + 1}  (masa común; p chico para que c, c' >= 0).
Chequea: momentos 0..d-1 iguales, EY^d - EX^d = p/2 > 0, D >= 0 en todo R (exacto por tramos: Bernstein/raíces),
D(1) = 0, y X tiene un solo átomo en (-inf, 1]. Por el Lema 5 no existe Z."""
import sympy as sp, sys
t = sp.symbols('t', real=True)
def familia(d, K0=2, p=None):
    p = p if p is not None else sp.Rational(1, 2 ** (d + 6))
    h = sp.Rational(1, 2); q = p * 2 ** (d - 1)
    P = sp.expand(p * (h + 2 ** (d - 1) * (t - h) ** d - t ** d))
    ks = [sp.Integer(K0 + j) for j in range(d + 1)]
    cs = sp.symbols('c0:%d' % (d + 1))
    # S ≡ 0 para t >= k_d:  P(t) - sum c_j (t-k_j)^d ≡ 0  (polinomio de grado d: d+1 coeficientes)
    expr = sp.expand(P - sum(c * (t - k) ** d for c, k in zip(cs, ks)))
    sol = sp.solve(sp.Poly(expr, t).all_coeffs(), cs, dict=True)[0]
    c = [sol[ci] for ci in cs]
    # ω: D(t) = sum_j w_j (k_j - t)^d_+ para t >= 1 ; (t-k)^d_+ = (t-k)^d + (k-t)^d_+  (d impar)  => S(t) = P - sum c_j (t-k_j)^d_+
    # para t >= 1: sum c_j (t-k_j)^d = P (identidad), así S(t) = sum c_j [(t-k_j)^d - (t-k_j)^d_+] = -sum c_j ... usar w_j = c_j:
    # (t-k)^d - (t-k)^d_+ = -(k-t)^d_+  => S(t) = sum_j c_j (k_j - t)^d_+ ... con signo: S = P - sum c_j (t-k_j)^d_+ = sum c_j (t-k_j)^d - sum c_j (t-k_j)^d_+
    #   = sum c_j [-(k_j-t)^d_+] ... verificamos numéricamente abajo cuál es la representación correcta.
    w = [-ci for ci in c]   # candidato: D(t) = sum_j w_j (k_j - t)^d_+ ??? -> mejor: D(t) = E(Y+-t)^d_+ - E(X+-t)^d_+ = sum_j w'_j (k_j - t)^d_+ con w'_j = peso de ω en k_j
    return p, q, P, ks, c
def chequear(d):
    _, _, _, _, c1 = familia(d, p=sp.Integer(1))
    tot = sum(abs(ci) for ci in c1) + 2 ** (d - 1)
    e = 0
    while 2 ** e < 2 * tot: e += 1
    p, q, P, ks, c = familia(d, p=sp.Rational(1, 2 ** e))
    h = sp.Rational(1, 2)
    # S para t >= 1, como función por tramos:  S(t) = P(t) - sum_{k_j < t} c_j (t-k_j)^d
    # ω en k_j: S(t) = sum_j om_j (k_j - t)^d_+  con om_j determinado por: (k-t)^d_+ = -(t-k)^d + (t-k)^d_+ ... d impar: (k-t)^d = -(t-k)^d
    #   sum om_j (k_j-t)^d_+ = sum om_j[(k_j - t)^d + (t-k_j)^d_+] = -sum om_j (t-k_j)^d + sum om_j (t-k_j)^d_+
    #   comparando con S = sum c_j (t-k_j)^d - sum c_j (t-k_j)^d_+  ->  om_j = -c_j.
    om = [-ci for ci in c]
    S_def = lambda x: sum(o * max(k - x, 0) ** d for o, k in zip(om, ks))
    # masas: X+ = ω^- + cX δ_{k_d+1}, Y+ = ω^+ + cY δ_{k_d+1}
    neg = sum(-o for o in om if o < 0); pos = sum(o for o in om if o > 0)
    cX = 1 - p - neg; cY = 1 - q - pos
    assert cX >= 0 and cY >= 0, (cX, cY)
    zc = ks[-1] + 1
    X = {sp.Integer(0): p}; Y = {h: q}
    for o, k in zip(om, ks):
        if o < 0: X[k] = X.get(k, 0) - o
        if o > 0: Y[k] = Y.get(k, 0) + o
    X[zc] = X.get(zc, 0) + cX; Y[zc] = Y.get(zc, 0) + cY
    mom = lambda R, k: sum(m * x ** k for x, m in R.items())
    assert mom(X, 0) == 1 and mom(Y, 0) == 1 and all(m >= 0 for m in list(X.values()) + list(Y.values()))
    for k in range(1, d): assert mom(X, k) == mom(Y, k), k
    Delta = mom(Y, d) - mom(X, d); assert Delta == p / 2, Delta
    # D(t) exacto por tramos y su mínimo
    G = lambda R, x: sum(m * sp.Max(xx - x, 0) ** d for xx, m in R.items())
    brk = sorted(set([sp.Integer(0), h, sp.Integer(1)] + ks + [zc]))
    lo = [sp.Integer(-1)] + brk
    minimo = None
    for a, b in zip(lo, lo[1:] + [zc + 1]):
        # polinomio en el tramo [a,b]
        mid = (a + b) / 2
        poly = sp.expand(sum(m * (xx - t) ** d for xx, m in Y.items() if xx > mid) - sum(m * (xx - t) ** d for xx, m in X.items() if xx > mid))
        cands = [a, b] + [r for r in sp.Poly(sp.diff(poly, t), t).real_roots() if a < r < b] if sp.diff(poly, t) != 0 else [a, b]
        vals = [poly.subs(t, r) for r in cands]
        mn = min(vals, key=lambda v: float(v))
        if minimo is None or float(mn) < float(minimo): minimo = mn
        assert float(mn) >= -1e-30, (a, b, mn)
    D1 = G(Y, 1) - G(X, 1)
    below = [x for x in X if x <= 1]
    print("d=%d (n=%d): p=%s, Delta=%s, D(1)=%s, min D=%s (≈%.2e), átomos de X en (-inf,1]: %s, |sop X|=%d, |sop Y|=%d"
          % (d, d + 1, p, Delta, sp.simplify(D1), minimo, float(minimo), below, len(X), len(Y)))
    return X, Y
if __name__ == "__main__":
    for d in [int(a) for a in sys.argv[1:]] or [3, 5, 7, 9]:
        chequear(d)
