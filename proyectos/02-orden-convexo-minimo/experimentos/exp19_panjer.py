"""Experimento 19: ¿existe la suma mínima en orden convexo con marginales de la clase de Panjer?
Marginales heterogéneas Poisson(λ), Bin(m,q) y BN(r,p) (incluida r<1), truncadas en L con la cola
renormalizada (sigue log-cóncava salvo BN r<1, que sigue decreciente). Se mide el gap t* del LP.
Uso: python exp19_panjer.py N n Lmax semilla"""
import sys, random, json, math
from lp_comun import gap
if __name__ == "__main__":
    N = int(sys.argv[1]); n = int(sys.argv[2]); L = int(sys.argv[3]); rng = random.Random(int(sys.argv[4]))
else:
    L = 10; rng = random.Random(0)
def trunc(p):
    # corta donde la cola restante es < 1e-5 (evita probabilidades minúsculas que enferman al LP)
    tot = sum(p); k = len(p)
    while k > 2 and sum(p[k-1:]) / tot < 1e-5: k -= 1
    p = p[:k]; s = sum(p); return [x / s for x in p]
def poisson(lam): return trunc([math.exp(-lam) * lam**k / math.factorial(k) for k in range(L + 1)])
def binom(m, q): return trunc([math.comb(m, k) * q**k * (1 - q)**(m - k) for k in range(m + 1)])
def nbin(r, p): return trunc([math.exp(math.lgamma(r + k) - math.lgamma(r) - math.lgamma(k + 1)) * p**r * (1 - p)**k for k in range(L + 1)])
def ley():
    t = rng.choice(["P", "B", "NB", "NBchica"])
    if t == "P": lam = round(rng.uniform(0.2, 3.0), 2); return f"P({lam})", poisson(lam)
    if t == "B": m = rng.randint(1, min(L, 6)); q = round(rng.uniform(0.1, 0.9), 2); return f"B({m},{q})", binom(m, q)
    if t == "NB": r = round(rng.uniform(1, 4), 2); p = round(rng.uniform(0.4, 0.9), 2); return f"BN({r},{p})", nbin(r, p)
    r = round(rng.uniform(0.2, 0.99), 2); p = round(rng.uniform(0.3, 0.9), 2); return f"BN({r},{p})", nbin(r, p)
if __name__ == "__main__":
    res = []; peor = (0, None)
    for it in range(N):
        leyes = [ley() for _ in range(n)]
        try:
            t, mk, w, x = gap([l[1] for l in leyes])
        except AssertionError:
            print("LP falló", [l[0] for l in leyes]); continue
        res.append((t, [l[0] for l in leyes]))
        if t > peor[0]: peor = (t, [l[0] for l in leyes])
        if t > 1e-5: print("GAP", round(t, 9), [l[0] for l in leyes], flush=True)
    print(f"n={n} L={L} casos={N} con gap>1e-5: {sum(t>1e-5 for t,_ in res)}  peor={peor}")
    json.dump(res, open(f"exp19_resultados_n{n}_L{L}.json", "w"), indent=0)
