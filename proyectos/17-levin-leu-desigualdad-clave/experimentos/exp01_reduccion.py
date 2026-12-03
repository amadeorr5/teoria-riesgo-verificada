"""exp01: (1) chequea que la forma reducida
   F·b!(m−b)! = Σ_{T⊇B,|T|=m} P_T/e_b(T) − Σ_{|T|=m} P_T/e_b(C),   m = c−k,
   P_T = perm(w_j^{a_i})_{j∈T, i≤m},  e_b(T) = e_b(w_j^r : j∈T),
   coincide con la ec. (2.1) por fuerza bruta (convención: las poblaciones de K reciben exponente 0);
(2) testea la condición suficiente g(S) := Σ_{T⊇S} P_T/e_b(T) ≤ g(B) para todo S ⊂ C con |S| = b."""
import itertools, math, random, sys

def sigmaK(K, c, k):
    Z = list(range(c - k, c)); KnZ = [x for x in sorted(K) if x not in Z]; ZnK = [x for x in Z if x not in K]
    s = list(range(c))
    for x, y in zip(KnZ, ZnK): s[x], s[y] = y, x
    return s

def wp(w, pi, a, conv):
    if conv == "inv": return math.prod(w[i] ** a[pi[i]] for i in range(len(a)))
    return math.prod(w[pi[i]] ** a[i] for i in range(len(a)))

def F_bruto(w, a, b, c, k, r, conv):
    astar = [r] * b + [0] * (c - b)
    allp = list(itertools.permutations(range(c)))
    full = sum(wp(w, p, a, conv) for p in allp) / sum(wp(w, p, astar, conv) for p in allp)
    tot = 0
    for K in itertools.combinations(range(b, c), k):
        s = sigmaK(K, c, k); free = [i for i in range(c) if i not in K]
        num = den = 0
        for perm in itertools.permutations(free):
            tau = list(range(c))
            for i, j in zip(free, perm): tau[i] = j
            pi = [s[tau[i]] for i in range(c)]
            num += wp(w, pi, a, conv); den += wp(w, pi, astar, conv)
        tot += num / den
    return tot - math.comb(c - b, k) * full

def perm(T, w, apos):
    return sum(math.prod(w[j] ** apos[i] for i, j in enumerate(p)) for p in itertools.permutations(T))

def esym(vals, b):
    return sum(math.prod(s) for s in itertools.combinations(vals, b))

def datos(w, a, b, c, k, r):
    m = c - k; apos = a[:m]
    rho = {}
    for T in itertools.combinations(range(c), m):
        rho[T] = perm(T, w, apos) / esym([w[j] ** r for j in T], b)
    return rho

def F_reducida(w, a, b, c, k, r):
    m = c - k; rho = datos(w, a, b, c, k, r)
    eC = esym([x ** r for x in w], b)
    lhs = sum(v for T, v in rho.items() if set(range(b)) <= set(T))
    rhs = sum(v * esym([w[j] ** r for j in T], b) for T, v in rho.items()) / eC
    return (lhs - rhs) / (math.factorial(b) * math.factorial(m - b))

def g_falla(w, a, b, c, k, r):
    rho = datos(w, a, b, c, k, r)
    g = {S: sum(v for T, v in rho.items() if set(S) <= set(T)) for S in itertools.combinations(range(c), b)}
    gB = g[tuple(range(b))]
    return max(g.values()) - gB, max(g, key=g.get)

def azar(rng, cmin, cmax):
    c = rng.randint(cmin, cmax); b = rng.randint(1, c - 1); k = rng.randint(1, c - b); r = rng.uniform(0.5, 3)
    w = sorted([1 + rng.expovariate(0.7) for _ in range(c)], reverse=True)
    top = sorted([r + rng.expovariate(1 / r) for _ in range(b - 1)], reverse=True)
    low = sorted([rng.uniform(1e-3, r) for _ in range(c - k - b)], reverse=True)
    return c, b, k, r, w, top + [r] + low + [0] * k

if __name__ == "__main__":
    rng = random.Random(1)
    err = {"inv": 0, "dir": 0}; neg = {"inv": 0, "dir": 0}
    for t in range(300):
        c, b, k, r, w, a = azar(rng, 3, 5)
        fr = F_reducida(w, a, b, c, k, r)
        for conv in ("inv", "dir"):
            fb = F_bruto(w, a, b, c, k, r, conv)
            err[conv] = max(err[conv], abs(fb - fr) / (1 + abs(fb)))
            neg[conv] += fb <= 0
    print("(1) error relativo máx. forma reducida vs (2.1):", err, " casos F<=0:", neg)
    peor = -1e9; ej = None; fallas = 0; n = 0
    for t in range(3000):
        c, b, k, r, w, a = azar(rng, 3, 7)
        d, S = g_falla(w, a, b, c, k, r); n += 1
        if d > 1e-9 * (1 + abs(d)): fallas += 1
        if d > peor: peor, ej = d, (c, b, k, r, [round(x, 3) for x in w], [round(x, 3) for x in a], S)
    print(f"(2) g(S) > g(B) en {fallas}/{n} casos; peor exceso {peor:.3e}; ejemplo {ej}")
