"""exp05 — Certificado del valor exacto de M_3 para θ = -1 (densidad (1-x)/2 en [-1,1], tres marginales idénticas).
Ver TEOREMA.md, Teorema 2. Este script hace las verificaciones numéricas que usa la prueba:
 (a) raíz s* de E(s) = 3 E[log|X| | bloque] - (2 log|α| + log|β|), con cambio de signo verificado en aritmética de intervalos;
 (b) signos de φ'' y ψ' en los tramos donde la prueba no es cualitativa (subdivisión con mpmath.iv);
 (c) g(1,1,1) = 2 ∫ φ' > 0 con una suma inferior rigurosa (φ' es creciente);
 (d) consistencia: valor primal V(s*) = 3 E φ (40 dígitos)."""
import mpmath as mp
from mpmath import iv
mp.mp.dps = 40; iv.dps = 30
Q = lambda u: 1 - 2 * mp.sqrt(1 - u); f = lambda x: (1 - x) / 2
def E(s):
    al, be = Q(s), Q(1 - s / 2); m = 1 - mp.mpf(3) / 2 * s
    return 3 * mp.quad(lambda x: mp.log(-x) * f(x), [al, be]) / m - (2 * mp.log(-al) + mp.log(-be))
# (a) la integral de log(-x)(1-x)/2 tiene primitiva cerrada: se evalúa en intervalos
def E_iv(s):
    s = iv.mpf(s); al = 1 - 2 * iv.sqrt(1 - s); be = 1 - 2 * iv.sqrt(s / 2)
    Fp = lambda x: (lambda v: (v * iv.log(v) - v) / 2 + (v * v * iv.log(v) / 2 - v * v / 4) / 2)(-x)  # primitiva en v=-x de log(v)(1+v)/2
    I = Fp(al) - Fp(be)
    return 3 * I / (1 - 3 * s / 2) - (2 * iv.log(-al) + iv.log(-be))
lo, hi = mp.mpf('0.5524369317662'), mp.mpf('0.5524369317663')
print("(a) E_iv(lo) =", E_iv(lo), " E_iv(hi) =", E_iv(hi))
assert E_iv(lo).a > 0 and E_iv(hi).b < 0
s = mp.findroot(E, (lo, hi), solver='anderson')
al, be = Q(s), Q(1 - s / 2); k = -al * al * be; x0 = 1 - mp.sqrt(2)
print("    s* =", s, "\n    α =", al, " β =", be, " κ =", k)
# (b) subdivisión en intervalos
def chequear(nombre, fn, a, b, N=2000):
    a, b = mp.mpf(a), mp.mpf(b); peor = None
    for i in range(N):
        I = iv.mpf([a + (b - a) * i / N, a + (b - a) * (i + 1) / N]); v = fn(I)
        assert v.a > 0, (nombre, I, v); peor = v.a if peor is None else min(peor, v.a)
    print("(b)", nombre, "> 0 en [%.4f, %.4f]; mínimo de la cota inferior %.4g" % (a, b, peor))
h = lambda x: (1 + x) * (3 - x) / 2
bL = lambda x: 1 - iv.sqrt(h(x)); dbL = lambda x: -(1 - x) / (2 * iv.sqrt(h(x)))
kR = lambda x: 1 - (1 - x) ** 2 / 2; aR = lambda x: 1 - 2 * iv.sqrt(kR(x)); daR = lambda x: -(1 - x) / iv.sqrt(kR(x))
# Encierros de α y β por intervalos a partir del corchete certificado de s* (no se usan los valores puntuales de findroot).
S = iv.mpf([lo, hi]); AL = 1 - 2 * iv.sqrt(1 - S); BE = 1 - 2 * iv.sqrt(S / 2)
X0 = 1 - iv.sqrt(iv.mpf(2))
print("    α ∈", AL, " β ∈", BE)
chequear("φ'' = b + x b' (tramo L, x en [x0, α])", lambda x: bL(x) + x * dbL(x), X0.a, AL.b)
chequear("-ψ' = -(2x b + x² b') (tramo L, x en [x0, α])", lambda x: -(2 * x * bL(x) + x * x * dbL(x)), X0.a, AL.b)
chequear("ψ' = a² + 2x a a' (tramo R, x en [β, 0])", lambda x: aR(x) ** 2 + 2 * x * aR(x) * daR(x), BE.a, 0)
# continuidad de φ' en α y β (identidades): φ'(α-) = α β = -κ/α ; φ'(β+) = α² = -κ/β
print("    continuidad:", al * (1 - mp.sqrt(h(al))) - al * be, al * be + k / al, (1 - 2 * mp.sqrt(1 - (1 - be) ** 2 / 2)) ** 2 - al ** 2)
# (c) g(1,1,1) = 2 ∫_{-1}^{1} φ'. Cota inferior que no depende de α, β: en [x0, α] y en el bloque φ' > 0, y en [β, 0]
#     a² > 0, así que ∫φ' >= ∫_{-1}^{x0} x b + ∫_0^1 a² (ambos integrandos crecientes: suma inferior por la izquierda).
#     (La prueba en TEOREMA.md usa además un argumento analítico sobre la diagonal; esto es un control independiente.)
inf = mp.mpf(0)
for (A, B, g) in [(iv.mpf(-1), X0, lambda x: x * bL(x)), (iv.mpf(0), iv.mpf(1), lambda x: aR(x) ** 2)]:
    N = 4000; hh = (B - A) / N
    for i in range(N): inf += mp.mpf((g(A + i * hh) * hh).a)
print("(c) ∫φ' >=", inf, " => g(1,1,1) >=", 2 * inf)
assert inf > 0
# (d) consistencia primal = dual
dL = lambda x: x * (1 - mp.sqrt(h(x))); dR = lambda x: (1 - 2 * mp.sqrt(1 - (1 - x) ** 2 / 2)) ** 2
def praw(x):
    if x <= al: return mp.quad(dL, [-1, x])
    I = mp.quad(dL, [-1, al])
    if x <= be: return I - k * (mp.log(-x) - mp.log(-al))
    return I - k * (mp.log(-be) - mp.log(-al)) + mp.quad(dR, [be, x])
V = mp.mpf(3) / 2 * mp.quad(lambda u: Q(u) ** 2 * Q(1 - u / 2), [0, s]) - k * (1 - mp.mpf(3) / 2 * s)
D = 3 * mp.quad(lambda x: praw(x) * f(x), [-1, al, be, 1]) + (1 - praw(1))
print("(d) M_3 = V(s*) =", V, "\n    3 E φ    =", D)
