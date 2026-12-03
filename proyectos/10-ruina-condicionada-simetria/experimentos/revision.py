"""Revisión independiente del proyecto 10 (Lorek–Markowski, Conj. 2.9). No reutiliza código del autor.

Q1. Teorema 1 exacto: r^i w'(n,i) = r^N w(n,i) con racionales, p(i) variables, r constante (N <= 7, n <= 30),
    y la ley condicional igual vía funciones generadoras racionales exactas (válido para TODO n).
Q2. Contraejemplo a la recíproca, N = 4, p = (1/5,1/7,1/5), r = (2,1/3,2): igualdad de las f.g.
    condicionadas como funciones racionales exactas, desde i = 1, 2, 3.
Q3. N = 3: la simetría desde i = 1 fuerza r(1) = r(2) (simbólico).
Q4. N = 4, i = 1: factorización simbólica de la condición de simetría (afirmación de exp03).
"""
from fractions import Fraction as Fr
import random
import sympy as sp

random.seed(20261202)
x = sp.symbols("x")


def w_table(N, p, q, nmax):
    """w[n][i] = P_i(T = n, X_T = N) por primer paso, exacto."""
    w = [[Fr(1) if i == N else Fr(0) for i in range(N + 1)]]
    for n in range(nmax):
        prev = w[-1]
        new = [Fr(0)] * (N + 1)
        for i in range(1, N):
            new[i] = p[i] * prev[i + 1] + q[i] * prev[i - 1] + (1 - p[i] - q[i]) * prev[i]
        w.append(new)
    return w


def gf_win(N, p, q):
    """U_i(x) = sum_n P_i(T=n, X_T=N) x^n, exacto (sympy), para i = 0..N."""
    u = sp.symbols(f"u0:{N + 1}")
    eqs = [sp.Eq(u[0], 0), sp.Eq(u[N], 1)]
    for i in range(1, N):
        eqs.append(sp.Eq(u[i], x * (p[i] * u[i + 1] + q[i] * u[i - 1] + (1 - p[i] - q[i]) * u[i])))
    sol = sp.solve(eqs, u, dict=True)[0]
    return [sp.together(sp.simplify(sol[u[i]])) for i in range(N + 1)]


def cond_gf(U, i):
    return sp.cancel(U[i] / U[i].subs(x, 1))


def main():
    out = []

    def P(*a):
        s = " ".join(str(t) for t in a)
        print(s); out.append(s)

    # Q1
    P("== Q1. Teorema 1 exacto ==")
    bad = 0; ncase = 0; badgf = 0
    for _ in range(60):
        N = random.randint(2, 7)
        r = Fr(random.randint(1, 9), random.randint(1, 9))
        p = [Fr(0)] * (N + 1); q = [Fr(0)] * (N + 1)
        for i in range(1, N):
            # p(i) variable con p + q = p(1+r) <= 1
            pmax = 1 / (1 + r)
            p[i] = pmax * Fr(random.randint(1, 20), 21)
            q[i] = r * p[i]
        w = w_table(N, p, q, 30); wp = w_table(N, q, p, 30)
        for n in range(31):
            for i in range(N + 1):
                if r ** i * wp[n][i] != r ** N * w[n][i]:
                    bad += 1
        ncase += 1
        if N <= 5:
            U, Up = gf_win(N, p, q), gf_win(N, q, p)
            for i in range(1, N):
                if sp.simplify(cond_gf(U, i) - cond_gf(Up, i)) != 0:
                    badgf += 1
    P(f"  {ncase} cadenas (p(i) variable, r constante): fallas de r^i w' = r^N w (n<=30): {bad}; "
      f"fallas de igualdad de f.g. condicionadas (N<=5, todos los i): {badgf}")

    # Q2
    P("\n== Q2. N = 4, p = (1/5,1/7,1/5), r = (2,1/3,2) ==")
    N = 4
    p = [0, sp.Rational(1, 5), sp.Rational(1, 7), sp.Rational(1, 5), 0]
    rr = [0, 2, sp.Rational(1, 3), 2, 0]
    q = [p[i] * rr[i] for i in range(N + 1)]
    P("  q =", q[1:4], "| p+q <= 1:", all(p[i] + q[i] <= 1 for i in range(1, 4)))
    U, Up = gf_win(N, p, q), gf_win(N, q, p)
    for i in (1, 2, 3):
        d = sp.simplify(cond_gf(U, i) - cond_gf(Up, i))
        P(f"  i = {i}: f.g. condicionada (p,q) - (q,p) = {d}")
    P("  f.g. condicionada desde i=1:", sp.factor(cond_gf(U, 1)))

    # Q3
    P("\n== Q3. N = 3 simbólico ==")
    p1, p2, q1, q2 = sp.symbols("p1 p2 q1 q2", positive=True)
    N = 3
    P3 = [0, p1, p2, 0]; Q3 = [0, q1, q2, 0]
    U, Up = gf_win(N, P3, Q3), gf_win(N, Q3, P3)
    for i in (1, 2):
        num = sp.factor(sp.numer(sp.together(cond_gf(U, i) - cond_gf(Up, i))))
        P(f"  i = {i}: numerador de la diferencia = {num}")

    # Q4
    P("\n== Q4. N = 4, i = 1 simbólico (p fijo genérico, r(i) libres) ==")
    a1, a2, a3, r1, r2, r3 = sp.symbols("a1 a2 a3 r1 r2 r3", positive=True)
    N = 4
    P4 = [0, a1, a2, a3, 0]; Q4 = [0, r1 * a1, r2 * a2, r3 * a3, 0]
    U, Up = gf_win(N, P4, Q4), gf_win(N, Q4, P4)
    num = sp.numer(sp.together(cond_gf(U, 1) - cond_gf(Up, 1)))
    coeffs = sp.Poly(sp.expand(num), x).coeffs()
    P("  factores de los coeficientes en x:")
    for c in coeffs:
        P("   ", sp.factor(c))
    return out


if __name__ == "__main__":
    main()


def q4_sustituido():
    """Q4b: con r3 = r1 (forzado por el último coeficiente), factorizar el resto."""
    a1, a2, a3, r1, r2 = sp.symbols("a1 a2 a3 r1 r2", positive=True)
    N = 4
    P4 = [0, a1, a2, a3, 0]; Q4 = [0, r1 * a1, r2 * a2, r1 * a3, 0]
    U, Up = gf_win(N, P4, Q4), gf_win(N, Q4, P4)
    num = sp.numer(sp.together(cond_gf(U, 1) - cond_gf(Up, 1)))
    cs = sp.Poly(sp.expand(num), x).coeffs()
    print("== Q4b. N = 4, i = 1, con r3 = r1: factores de los coeficientes ==")
    for c in cs:
        print("   ", sp.factor(c))
    g = cs[0]
    for c in cs[1:]:
        g = sp.gcd(g, c)
    print("  mcd de todos los coeficientes:", sp.factor(g))


if __name__ == "__main__" and len(__import__("sys").argv) > 1 and __import__("sys").argv[1] == "q4b":
    q4_sustituido()
