"""exp01: (a) control exacto en racionales de la Conjetura 2.9 (r constante, p(i) variable);
(b) ¿la simetría de la ley de W fuerza r constante? Caso N = 3 simbólico."""
import random
from fractions import Fraction as F
import sympy as sp

def w_table(N, p, q, nmax):
    # w[n][i] = P_i(T = n, X_T = N)
    w = [[F(1) if i == N else F(0) for i in range(N+1)]]
    for n in range(nmax):
        prev = w[-1]; cur = [F(0)]*(N+1)
        for i in range(1, N):
            cur[i] = p[i]*prev[i+1] + q[i]*prev[i-1] + (1-p[i]-q[i])*prev[i]
        w.append(cur)
    return w

random.seed(1)
maxdiff = 0
for trial in range(200):
    N = random.randint(2, 8)
    r = F(random.randint(1, 9), random.randint(1, 9))
    p = [F(0)]*(N+1); q = [F(0)]*(N+1)
    for i in range(1, N):
        # p(i) con p+q <= 1
        p[i] = F(random.randint(1, 20), 20) / (1 + r) ; q[i] = r*p[i]
    A = w_table(N, p, q, 40); B = w_table(N, q, p, 40)
    for i in range(1, N+1):
        for n in range(41):
            # r^i w'(n,i) = r^N w(n,i)  (identidad exacta)
            assert r**i * B[n][i] == r**N * A[n][i]
print('(a) 200 casos al azar, N<=8, n<=40: r^i w\'(n,i) = r^N w(n,i) exacto en todos')

# (b) N = 3, estados 1,2. Funciones generadoras exactas.
z = sp.symbols('z')
p1, q1, p2, q2 = sp.symbols('p1 q1 p2 q2', positive=True)
def gen(p1, q1, p2, q2):
    # G_i(z) = E_i[z^T; X_T = 3]
    G1, G2 = sp.symbols('G1 G2')
    s1, s2 = 1-p1-q1, 1-p2-q2
    sol = sp.solve([G1 - z*(p1*G2 + s1*G1), G2 - z*(p2*1 + q2*G1 + s2*G2)], [G1, G2], dict=True)[0]
    return sp.simplify(sol[G1]), sp.simplify(sol[G2])
G1, G2 = gen(p1, q1, p2, q2); H1, H2 = gen(q1, p1, q2, p2)
for (Ga, Ha, name) in [(G1, H1, 'i=1'), (G2, H2, 'i=2')]:
    cond = sp.together(Ga/Ga.subs(z, 1) - Ha/Ha.subs(z, 1))
    num = sp.factor(sp.numer(cond))
    print(name, 'numerador de la diferencia de f.g.p. condicionales:', num)
