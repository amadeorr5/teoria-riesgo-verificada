"""Revisión del proyecto 15 (contraejemplo a la Conjetura 4.2 de Liu–Xia).

Independiente de exp01–exp09. Chequeos:
  V1  Solución de Stein para h = 1[k,inf) con la fórmula estándar (Barbour–Holst–Janson):
        f(j+1) = (1/(lam pi_j)) sum_{i<=j} pi_i (h(i) - P(Y>=k)),  f(0) := f(1) (convención de Liu–Xia).
      Se chequea el residuo de la ecuación, se calculan sup|Delta f| a cada lado de k y se comparan con
      las fórmulas cerradas del Lema 4.1(iii), en lam = 3/2, k = 2 y en una grilla.
  V2  Lema 1 (G) y la forma (⋆), simbólico; Prop. 3 (G = 2.75E - 12.5E^2), exacto.
  V3  Prop. 2: la reducción algebraica, el umbral, y que es la mitad del de Lu–Tan–Xia; barrido numérico.
  V4  La prueba de LTX (Apéndice) da, sin más, el umbral de la mitad.
Uso: python revision.py
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 60
OK = True


def check(c, msg):
    global OK
    print(("OK   " if c else "FALLA ") + msg)
    OK = OK and bool(c)


def stein(lam, k, N=None):
    """Solución acotada: para j < k se usa la suma por la izquierda,
    f(j+1) = (1/(lam pi_j)) sum_{i<=j} pi_i (h(i) - p), y para j >= k la equivalente por la derecha,
    f(j+1) = -(1/(lam pi_j)) sum_{i>j} pi_i (h(i) - p) (las dos coinciden porque E[h(Y) - p] = 0;
    la de la derecha evita la cancelación catastrófica en la cola)."""
    lam = mp.mpf(lam)
    N = N or int(k + 10 * lam + 60)
    M = N + 400
    pi = [mp.e**(-lam) * lam**j / mp.factorial(j) for j in range(M)]
    p = mp.fsum(pi[k:])                          # P(Y >= k), sumando la cola
    h = lambda j: 1 if j >= k else 0
    f = [None] * (N + 2)
    acc = mp.mpf(0)
    for j in range(k):
        acc += pi[j] * (h(j) - p)
        f[j + 1] = acc / (lam * pi[j])
    for j in range(k, N + 1):
        f[j + 1] = -(1 - p) * mp.fsum(pi[j + 1:]) / (lam * pi[j])
    f[0] = f[1]
    res = max(abs(lam * f[j + 1] - j * f[j] - (h(j) - p)) for j in range(1, N))
    d = [f[i + 1] - f[i] for i in range(N)]
    return f, d, p, pi, res


def cerradas(lam, k):
    lam = mp.mpf(lam)
    pi = lambda j: mp.e**(-lam) * lam**j / mp.factorial(j)
    F = lambda n: mp.fsum(pi(i) for i in range(n + 1)) if n >= 0 else mp.mpf(0)
    Fb = lambda n: 1 - F(n - 1)
    C0 = F(k - 1) / (k * pi(k))
    Cm = C0 * (1 - F(k - 2) / F(k - 1) * lam / (k - 1))
    Cp = C0 * (1 - Fb(k + 1) / Fb(k) * k / lam)
    return Cm, Cp


print("== V1: ecuación de Stein, solución directa ==")
f, d, p, pi, res = stein(mp.mpf(3) / 2, 2)
check(res < mp.mpf(10)**-40, f"lam=3/2, k=2: residuo de la ecuación de Stein {mp.nstr(res, 3)}")
E = mp.e**(-mp.mpf(3) / 2)
check(abs(p - (1 - mp.mpf(5) / 2 * E)) < 1e-45, "P(Y>=2) = 1 - (5/2)E")
check(d[0] == 0, "Delta f(0) = 0 por la convención f(0) = f(1)")
check(abs(d[1] / p + mp.mpf(4) / 9) < 1e-40, f"|Delta f(1)|/P(Y>=2) = {mp.nstr(abs(d[1]) / p, 20)} = 4/9 (Delta f(1) = {mp.nstr(d[1], 8)} < 0)")
check(abs(d[1] - (-p / (mp.mpf(9) / 4))) < 1e-45, "Delta f(1) = -P(Y>=2)/lam^2")
supm = max(abs(x) for x in d[:2]) / p
supp = max(abs(x) for x in d[2:]) / p
check(abs(supp - d[2] / p) < 1e-45, f"sup_{{i>=2}} |Delta f(i)| se alcanza en i=2 (Delta f decrece: {[mp.nstr(x, 5) for x in d[2:6]]})")
Cm, Cp = cerradas(mp.mpf(3) / 2, 2)
check(abs(supm - Cm) < 1e-45 and abs(supp - Cp) < 1e-45,
      f"directo = Lema 4.1(iii): C1- = {mp.nstr(supm, 15)}, C1+ = {mp.nstr(supp, 15)}")
check(supm < supp, f"C1- < C1+ (brecha {mp.nstr(supp - supm, 6)}): la conjetura falla en lam=3/2, k=2")
check(abs(Cp - mp.mpf(10) / 9 * (1 - (1 - E * mp.mpf(29) / 8) / (1 - E * mp.mpf(5) / 2) * mp.mpf(4) / 3)) < 1e-45,
      "C1+ = (10/9)(1 - (4/3)(1 - 29E/8)/(1 - 5E/2)), la forma de Lean")
# grilla: directo vs cerradas, y signo
mal = 0; fallas = []; n = 0
for lam in [mp.mpf(x) / 10 for x in range(3, 120, 7)]:
    for k in range(max(2, int(mp.floor(lam)) + 1), int(lam + 6 * mp.sqrt(lam) + 8)):
        f, d, p, pi, res = stein(lam, k)
        sm = max(abs(x) for x in d[:k]) / p
        sp_ = max(abs(x) for x in d[k:]) / p
        cm, cp = cerradas(lam, k)
        n += 1
        if abs(sm - cm) > 1e-30 * cm or abs(sp_ - cp) > 1e-30 * cp or res > 1e-25:
            mal += 1
        if sm <= sp_:
            fallas.append((float(lam), k, k == int(mp.ceil(lam))))
check(mal == 0, f"Lema 4.1(iii) = solución directa en {n} pares (lam, k) con k > lam")
check(all(c for _, _, c in fallas), f"las {len(fallas)} fallas están todas en k = ceil(lam): {fallas}")

print("== V2: Lema 1 y Prop. 3 ==")
a, b, m, lam_, x = sp.symbols("a b m lambda x", positive=True)
k = x + 1
pik = lam_ * m / k
lhs = lam_ * (a - m) / ((k - 1) * a)            # F(k-2)/F(k-1) * lam/(k-1)
rhs = k * (b - pik) / (lam_ * b)                # Fbar(k+1)/Fbar(k) * k/lam
G = ((x - lam_) * (x + lam_) + x) * a * b - lam_ * m * (x * a - lam_ * b)
check(sp.simplify((rhs - lhs) * k * (k - 1) * a * b * lam_ / k - G) == 0 or
      sp.simplify((rhs - lhs) - G / (x * a * b * lam_)) == 0,
      "C1- - C1+ = C0 (rhs - lhs) y rhs - lhs = G/(x a b lam): mismo signo que G")
r, s = sp.symbols("r s", positive=True)
c = x * (x + 1) - lam_**2
check(sp.expand(G.subs({a: s * m, b: r * m}) / m**2 - (s * (c * r - lam_ * x) + lam_**2 * r)) == 0,
      "G/m^2 = s(cr - lam x) + lam^2 r, de donde (⋆) r > lam x s/(lam^2 + c s) si c > 0")
Es = sp.symbols("E", positive=True)
G3 = G.subs({x: 1, lam_: sp.Rational(3, 2), a: sp.Rational(5, 2) * Es, m: sp.Rational(3, 2) * Es,
             b: 1 - sp.Rational(5, 2) * Es})
check(sp.expand(G3 - (sp.Rational(11, 4) * Es - sp.Rational(25, 2) * Es**2)) == 0, "Prop. 3: G = 2.75E - 12.5E^2")
check(sp.Rational(11, 4) / sp.Rational(25, 2) == sp.Rational(11, 50), "G < 0  <=>  E > 11/50  <=>  e^3 < (50/11)^2")
check(mp.e**3 < (mp.mpf(50) / 11)**2, f"e^3 = {mp.nstr(mp.e**3, 8)} < (50/11)^2 = {mp.nstr((mp.mpf(50)/11)**2, 8)}")
check(mp.mpf("2.7182818286")**3 < (mp.mpf(50) / 11)**2, "la cota de Lean 2.7182818286^3 < (50/11)^2")
check(1 - mp.mpf(5) / 2 * mp.mpf(2) / 5 >= 0 and mp.e**(-1.5) < 0.4, "E < 2/5 (Lean: e^{3/2} > 5/2)")

print("== V3: Prop. 2 ==")
expr = sp.expand((x + 2 + lam_) * c - x * (x + 1) * (x + 2))
check(sp.expand(expr - lam_ * (x * (x + 1) - lam_ * (x + 2 + lam_))) == 0,
      "(x+2+lam)c - x(x+1)(x+2) = lam[x(x+1) - lam(x+2+lam)]")
xs = sp.solve(sp.Eq(x * (x + 1), lam_ * (x + 2 + lam_)), x)
xpos = [z for z in xs if sp.simplify(z.subs(lam_, 1)) > 0][0]
check(sp.simplify(xpos - ((lam_ - 1) + sp.sqrt((5 * lam_ + 1) * (lam_ + 1))) / 2) == 0,
      "x* = [(lam-1) + sqrt((5lam+1)(lam+1))]/2, k* = x*+1 = [(lam+1) + sqrt(...)]/2")
kLTX = (lam_ + 1) + sp.sqrt((lam_ + 1) * (5 * lam_ + 1))
check(sp.simplify(kLTX / 2 - (xpos + 1)) == 0, "k* = umbral de LTX / 2 exactamente")
check(all(float(xpos.subs(lam_, L)) > L for L in [0.01, 0.5, 1, 3, 10, 100, 1e4]), "x* > lam (así c > 0 y vale (⋆))")
# barrido: C1- > C1+ para todo k >= k* (Prop. 2), y también para k >= lam+1 hasta donde se mira
viol = 0; viol_c = 0; tot = 0
for L in [mp.mpf(x) / 20 for x in range(1, 400, 9)]:
    kst = float(xpos.subs(lam_, float(L))) + 1
    for kk in range(max(2, int(mp.floor(L)) + 1), int(L + 8 * mp.sqrt(L) + 15)):
        cm, cp = cerradas(L, kk)
        tot += 1
        if kk >= kst and not cm > cp:
            viol += 1
        if kk >= L + 1 and not cm > cp:
            viol_c += 1
check(viol == 0, f"Prop. 2: sin violaciones con k >= k* ({tot} pares)")
check(viol_c == 0, "versión corregida (k >= lam+1): sin violaciones en la misma grilla [N]")

print("== V4: la prueba de LTX ==")
# LTX: cociente <= (1 + (k+1)/lam) lam^2/(k(k-1)) < 1  <=>  k^2 - (lam+1)k - lam(lam+1) > 0
kk = sp.symbols("k", positive=True)
cond = sp.expand(kk * (kk - 1) - lam_**2 * (1 + (kk + 1) / lam_))
raiz = [z for z in sp.solve(cond, kk) if sp.simplify(z.subs(lam_, 1)) > 0][0]
check(sp.simplify(raiz - kLTX / 2) == 0,
      "la cota del Apéndice de LTX ya da k > [(lam+1)+sqrt((lam+1)(5lam+1))]/2: su enunciado pierde un factor 2")

print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
