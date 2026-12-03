"""Revisión 3 del proyecto 31 (Teorema E, SINGULAR.md). Revisión asistida por IA, hecha por un agente independiente.
Parte X: LP exacto propio (resolver() de experimentos/revision.py: grilla completa, marginal por coordenada, una restricción
         por cada K con |K| = k, certificados primal y dual racionales), sobre el contraejemplo explícito f = x^2 + x_+
         (n = 4, k = 2, soporte +-{2/5, 1/2, 3/5}) y sobre los 8 casos de car05.
Parte Y: soporte discreto de X: existe JM (n-CM) y el acoplamiento del Paso 2 (U_1 = -(k-1)V, U_j = V) tiene las marginales
         correctas, no es JM y da S_L = a exacto cuando 1 en L.
Parte C: versión continua, f = x^2 + x_+ (átomo de f'' en 0): valor exacto del acoplamiento del Paso 2 contra la JM esférica
         del Paso 1, con formas cerradas a 50 dígitos; la brecha debe ser de orden h (no h^2)."""
import importlib.util, itertools, os, sys
from fractions import Fraction as Fr
from math import comb
sys.stdout.reconfigure(encoding="utf-8")
aqui = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rev1", os.path.join(aqui, "..", "experimentos", "revision.py"))
rev1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(rev1)

def soporte_car05(n, k, pp, esc=Fr(1)):
    p = -(k - 1) * pp
    c1 = {p + (k - 1) * d for d in (-1, 0, 1)}; c2 = {pp + d for d in (-1, 0, 1)}
    vals = sorted(c1 | c2); prob = []
    for v in vals:
        q = Fr(0)
        if v in c1: q += Fr(1, 3 * n)
        if v in c2: q += Fr(n - 1, 3 * n)
        prob.append(q)
    return [v * esc for v in vals], prob, p * esc, pp * esc

def X(nombre, n, k, vals, prob, f):
    Ks = rev1.subconj(n, [k])
    A = rev1.resolver(n, vals, prob, f, Ks, False); J = rev1.resolver(n, vals, prob, f, Ks, True)
    ok = A['estado'] == 'ok' and J['estado'] == 'ok' and A['cert'] and J['cert']
    print(f"  {nombre}: optimo {A.get('VP')} (cert {A.get('cert')}), mejor JM {J.get('VP')} (cert {J.get('cert')}), "
          f"brecha {J['VP'] - A['VP'] if ok else '?'}", flush=True)
    return A, J

def Y(n, k, vals, prob, p, pp, paso=Fr(1)):
    # acoplamiento del Paso 2 en versión discreta: V uniforme en {-1,0,1}; lugar 1 = p - (k-1)V, lugares 2..n = pp + V; lugares al azar
    w = {}
    for d in (-paso, Fr(0), paso):
        base = [p - (k - 1) * d] + [pp + d] * (n - 1)
        perms = set(itertools.permutations(base))
        for q in perms: w[q] = w.get(q, 0) + Fr(1, 3) / len(perms)
    marg_ok = all(sum(m for x, m in w.items() if x[i] == v) == pr for i in range(n) for v, pr in zip(vals, prob))
    sumas = {sum(x) for x in w}
    a = p + (k - 1) * pp
    exacto = all(sum(x[i] for i in L) == a for d in (-paso, Fr(0), paso)
                 for x in [tuple([p - (k - 1) * d] + [pp + d] * (n - 1))] for L in itertools.combinations(range(n), k) if 0 in L)
    print(f"  Paso 2 discreto: marginales = F: {marg_ok}; sumas posibles {sorted(sumas)} (no es JM: {len(sumas) > 1}); "
          f"S_L = a = {a} para todo L que contiene al lugar 1: {exacto}")

if __name__ == "__main__":
    parte = sys.argv[1] if len(sys.argv) > 1 else "todo"
    if parte in ("X", "todo"):
        print("### Parte X1: contraejemplo explícito f = x^2 + x_+, n = 4, k = 2, soporte +-{2/5,1/2,3/5}, pesos 1/12 (neg) y 1/4 (pos)")
        vals, prob, p, pp = soporte_car05(4, 2, 5, Fr(1, 10))
        print(f"  soporte {[str(v) for v in vals]}, pesos {[str(q) for q in prob]}, p = {p}, p' = {pp}")
        f1 = lambda x: x * x + max(Fr(0), x)
        X("x^2 + x_+", 4, 2, vals, prob, f1)
        Y(4, 2, vals, prob, p, pp, Fr(1, 10))
        print("### Parte X2: los 8 casos de car05 (soportes enteros, f = x^2 + M x_+)")
        for M in (1, 10):
            f = (lambda M: (lambda x: x * x + M * max(Fr(0), x)))(M)
            for n, k, pp in ((4, 2, 5), (5, 2, 5), (5, 3, 5), (6, 3, 4)):
                vals, prob, p, pp_ = soporte_car05(n, k, pp)
                X(f"M={M} n={n} k={k} soporte={[int(v) for v in vals]}", n, k, vals, prob, f)
                if M == 10: Y(n, k, vals, prob, p, pp_)
    if parte in ("P", "todo"):
        print("### Parte P: Teorema E' (anchos iguales), casos de car07: k-1 cumulos en p, n-k+1 en p', desplazamientos en {-1,0,1}, a = 0")
        for M, casos in ((20, ((5, 3, 4), (6, 3, 4), (6, 4, 6))), (100, ((6, 4, 6),))):
            f = (lambda M: (lambda x: x * x + M * max(Fr(0), x)))(M)
            for n, k, pp in casos:
                pc = Fr(-pp, k - 1); assert (k - 1) * pc + pp == 0
                va = {pc + d: Fr(k - 1, 3 * n) for d in (-1, 0, 1)}
                for d in (-1, 0, 1): va[pp + d] = va.get(pp + d, 0) + Fr(n - k + 1, 3 * n)
                vals = sorted(va); prob = [va[v] for v in vals]
                X(f"M={M} n={n} k={k} soporte={[str(v) for v in vals]} pesos={[str(q) for q in prob]}", n, k, vals, prob, f)
    if parte in ("C", "todo"):
        from mpmath import mp, mpf, sqrt
        mp.dps = 50
        print("### Parte C: continuo, f = x^2 + x_+, a = 0 (quiebre), b = 1; Paso 2 contra la JM esférica del Paso 1")
        def Ef(s, rho):                      # E f(s + W), W ~ Unif[-rho, rho], f = x^2 + x_+
            if rho == 0: return s * s + max(s, 0)
            if s >= rho: g = s
            elif s <= -rho: g = mpf(0)
            else: g = (s + rho) ** 2 / (4 * rho)
            return s * s + rho * rho / 3 + g
        for n, k, us in ((4, 2, [(1, 0), (0, 1), (0, -1)]), (5, 3, [(1, 0), (1, 0), (0, 1), (0, -1)]), (5, 2, [(1, 0), (0, 1), (0, -1), (1, 0)])):
            us = [(mpf(x), mpf(y)) for x, y in us]
            w = (sum(u[0] for u in us), sum(u[1] for u in us))
            if abs(sqrt(w[0] ** 2 + w[1] ** 2) - (k - 1)) > mpf(10) ** -40:
                # n=5,k=2: ajustar a |w| = 1 con dos vectores a +-120 grados
                us = [(mpf(1), mpf(0)), (mpf(-1) / 2, sqrt(3) / 2), (mpf(-1) / 2, -sqrt(3) / 2), (mpf(1), mpf(0))]
                w = (sum(u[0] for u in us), sum(u[1] for u in us))
            assert abs(sqrt(w[0] ** 2 + w[1] ** 2) - (k - 1)) < mpf(10) ** -40
            a, b = mpf(0), mpf(1); pp = b / k; p = a - (k - 1) * pp
            hmax = abs(a - b) / (2 * n * (k - 1))
            lim = sum(sqrt(sum(sum(us[j - 1][c] for j in range(1, n) if j not in L) ** 2 for c in (0, 1))) / 4
                      for L in itertools.combinations(range(n), k) if 0 in L) / comb(n, k)
            print(f"  n={n} k={k}: limite predicho de brecha/h = C(n,k)^-1 sum_(L con 1) r_L/4 = {mp.nstr(lim, 10)}")
            print(f"  n={n} k={k}: p={mp.nstr(p, 6)} p'={mp.nstr(pp, 6)}, h < {mp.nstr(hmax, 4)}")
            for h in ('0.02', '0.01', '0.003', '0.001', '0.0001'):
                h = mpf(h)
                if not h < hmax: continue
                tot_w = tot_j = mpf(0); cnt = 0
                for L in itertools.combinations(range(n), k):
                    cnt += 1
                    if 0 in L:
                        tot_w += Ef(a, mpf(0))
                        J = [j for j in range(1, n) if j not in L]          # W_L = -<sum_{j fuera de L, j>=2} u_j, xi>
                        v = (sum(us[j - 1][0] for j in J), sum(us[j - 1][1] for j in J))
                        tot_j += Ef(a, h * sqrt(v[0] ** 2 + v[1] ** 2))
                    else:
                        tot_w += Ef(b, h * k)
                        v = (sum(us[j - 1][0] for j in L), sum(us[j - 1][1] for j in L))
                        tot_j += Ef(b, h * sqrt(v[0] ** 2 + v[1] ** 2))
                d = (tot_j - tot_w) / cnt
                pred = None
                print(f"     h={mp.nstr(h, 3):7s} (JM esferica) - (Paso 2) = {mp.nstr(d, 12):>20s}   /h = {mp.nstr(d / h, 10)}")
