"""exp04: signo de G contra C1- - C1+ calculados resolviendo la ecuación de Stein directamente
(misma construcción que relevamientos/radar/lx2.py, copiada acá para que el proyecto sea autocontenido)."""
from mpmath import mp, mpf, exp, factorial, gammainc
mp.dps = 60

def C(l, k):
    l = mpf(l); N = int(k + l + 80)
    pi = [exp(-l) * l ** j / factorial(j) for j in range(N + 2)]
    Eh = 1 - sum(pi[:k])
    Fl = lambda n: gammainc(n + 1, l, mp.inf, regularized=True) if n >= 0 else mpf(0)
    Fu = lambda n: gammainc(n, 0, l, regularized=True) if n > 0 else mpf(1)
    f = [mpf(0)] * (N + 2)
    for j in range(N):
        cum = -Fu(k) * Fl(j) if j < k else -Fl(k - 1) * Fu(j + 1)
        f[j + 1] = cum / (l * pi[j])
    f[0] = f[1]
    d = [f[i + 1] - f[i] for i in range(N - 5)]
    return max(abs(x) for x in d[1:k]) / Eh, max(abs(x) for x in d[k:]) / Eh

def G(l, k):
    l = mpf(l); x = k - 1
    a = gammainc(x + 1, l, mp.inf, regularized=True); b = gammainc(x + 1, 0, l, regularized=True)
    m = exp(-l) * l ** x / factorial(x)
    return ((x - l) * (x + l) + x) * a * b - l * m * (x * a - l * b)

dist = 0; n = 0
for l, k in [(1.5, 2), (1.41, 2), (1.39, 2), (0.9, 2), (3.3, 4), (3.8, 4), (9.99, 10), (9.5, 10), (9.2, 11), (20.5, 21), (20.1, 21), (5, 9), (2.2, 6), (39.5, 40), (39.2, 40)]:
    cm, cp = C(l, k); g = G(l, k); n += 1
    igual = (cm > cp) == (g > 0); dist += not igual
    print(f"λ={l}, k={k}: C1-={mp.nstr(cm, 8)}, C1+={mp.nstr(cp, 8)}, G={mp.nstr(g, 6)}  {'coincide' if igual else 'DISTINTO'}")
print("distintos:", dist, "de", n)
