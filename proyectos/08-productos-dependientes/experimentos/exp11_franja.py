"""exp11 — Cierre de la franja (θ_c, -2/3) del régimen A (TEOREMA.md, Teorema 3 (A), Lema de la franja).
Criterio analítico: si en el s con α/β = 5 se cumple E(s) < 0, hay raíz s* con λ = α/β > 5, y las tres desigualdades de
signo se siguen de λ > 4(1+|β|). Con W = |X|/|β| en [1, λ] y densidad ∝ 1 + c w (c = |θ||β|):
   E = 3 E[log W] - 2 log λ <= E0(λ) + 3 |α| (λ-1) log λ / (4 λ),   E0(λ) = 3(λ log λ - λ + 1)/(λ - 1) - 2 log λ.
Como |α| < |x0(θ)| con x0 = Q(1+θ/2), basta E0(5) + 3|x0|·4·log5/20 < 0. Se verifica por intervalos para θ en [-0.67, -2/3]."""
from mpmath import iv, mpf
iv.dps = 30
lam = iv.mpf(5)
E0 = 3 * (lam * iv.log(lam) - lam + 1) / (lam - 1) - 2 * iv.log(lam)
K = 3 * (lam - 1) * iv.log(lam) / (4 * lam)
print("E0(5) =", E0, "  constante K =", K)
peor = None; N = 2000; a, b = mpf('-0.67'), mpf(-2) / 3
for i in range(N):
    TH = iv.mpf([a + (b - a) * i / N, a + (b - a) * (i + 1) / N])
    d = 1 + TH * (2 + 3 * TH)
    x0 = (-1 + iv.sqrt(d)) / TH
    cota = E0 + K * abs(x0).b if False else E0 + K * iv.mpf(max(abs(x0.a), abs(x0.b)))
    assert cota.b < 0, (TH, cota)
    peor = cota.b if peor is None else max(peor, cota.b)
print("Para todo θ en [-0.67, -2/3): E(s_5) <= %s < 0" % peor)
print("|x0(-0.67)| =", abs((-1 + iv.sqrt(1 + iv.mpf('-0.67') * (2 + 3 * iv.mpf('-0.67')))) / iv.mpf('-0.67')))
