"""exp20 — Fase 3 (σ < -2): certificados por intervalos para el tramo ρ < 0 y la ubicación de ρ_T (sección 10 de TEOREMA.md).
En la fase 3 todas las θ_i < 0, a_i ≤ (|σ|-2)/2 ≤ 1/2 desde ρ = 0, y u_i = D_i/κ ∈ [-(1+ρ)/4, 0] ⊂ [-1/4, 0].
Con κ = 1: q_l = 1+ρ-(1-ρ)u_l, p_l = (1-u_l)/q_l, e_l = (1-u_l²)/q_l,
     m_i = (1+u_i)(ρ Σe + (1-u_i)(Σp - 2)) / (q_i Σe),    ρμ = (Σp - 2)/Σe.
(a) en la caja ρ ∈ [-1/5, 0], u ∈ [-1/4, 0]³ (simétrica, basta i = 1):
      0 < m_1 < 1,   Σp > 2 (ρ sigue bajando),   m_1/(1+u_1) - |ρ|[(1-m_2)/(1-u_2) + (1-m_3)/(1-u_3)] > 0 (|P| crece);
(b) control: la fórmula de m_i en (u, ρ) contra el sistema lineal 4×4 de exp18 en puntos al azar con ρ < 0;
(c) ubicación de ρ_T: con λ0 = |ρ| y W uniforme en [λ0, 1], E0 = 3 E_u[log W] - log λ0;
      E ≥ E0 > 0 si λ0 ≤ 0,1165 (inclinación creciente) y E ≤ E0 + 3·(1/2)·Cov_u(log W, W) < 0 en λ0 = 1/5.
      Por lo tanto la primera raíz ρ_T está en [-1/5, -0,1165]."""
import numpy as np
from mpmath import iv, mpf
import mpmath as mp
iv.dps = 25
def m_y_cond(R, u1, u2, u3):
    us = [u1, u2, u3]
    q = [1 + R - (1 - R) * u for u in us]
    p = [(1 - u) / qq for u, qq in zip(us, q)]
    e = [(1 - u * u) / qq for u, qq in zip(us, q)]
    Sp = p[0] + p[1] + p[2]; Se = e[0] + e[1] + e[2]
    m = [(1 + us[i]) * (R * Se + (1 - us[i]) * (Sp - 2)) / (q[i] * Se) for i in range(3)]
    cP = m[0] / (1 + u1) + R * ((1 - m[1]) / (1 - u2) + (1 - m[2]) / (1 - u3))   # R = ρ ≤ 0, así que +R·(...) = -|ρ|(...)
    return m[0], Sp - 2, cP
# (a)
def caja_ok(R, U1, U2, U3):
    m1, sp2, cP = m_y_cond(R, U1, U2, U3)
    return m1.a > 0 and m1.b < 1 and sp2.a > 0 and cP.a > 0
pila = [(iv.mpf(['-0.2', '0']), iv.mpf(['-0.25', '0']), iv.mpf(['-0.25', '0']), iv.mpf(['-0.25', '0']), 0)]
n = 0
while pila:
    R, A1, A2, A3, p = pila.pop(); n += 1
    if caja_ok(R, A1, A2, A3): continue
    assert p < 30, ("no cierra", R, A1, A2, A3)
    anchos = [R.delta, A1.delta, A2.delta, A3.delta]; k = int(np.argmax([float(x) for x in anchos]))
    B = [R, A1, A2, A3]; mid = (B[k].a + B[k].b) / 2
    for half in (iv.mpf([B[k].a, mid]), iv.mpf([mid, B[k].b])):
        C = list(B); C[k] = half; pila.append((*C, p + 1))
print("(a) en ρ ∈ [-1/5, 0], u ∈ [-1/4, 0]³: 0 < m_i < 1, Σp > 2 y |P| creciente, por intervalos (%d cajas)" % n)
# (b)
src = open('exp18_fases_general.py', encoding='utf-8').read()
i = src.index('def sistema'); j = src.index('def formula')
exec(src[:src.index('# (1)')].replace('import numpy as np, sympy as sp', 'import numpy as np') + src[i:j])
rng = np.random.default_rng(3); err = 0
for _ in range(3000):
    thv = -rng.uniform(0, 1, 3); av = rng.uniform(0.01, 0.5, 3); rho = -rng.uniform(0, 0.99)
    z = np.concatenate([av, [rho]]); _, m = sistema(thv, z)
    kap = ((1 + rho) * av[0] / 2 - thv[0] * (1 - rho**2) * av[0]**2 / 4) / (1 + rho)
    # para comparar hace falta que los tres a_i compartan κ: se recalculan a_2, a_3 desde κ
    w = 1 - rho
    av = np.array([4 * kap / (1 + np.sqrt(1 - 4 * t * w * kap)) for t in thv]); z = np.concatenate([av, [rho]])
    _, m = sistema(thv, z)
    u = (1 + rho) * thv * av**2 / 4 / kap
    mu_ = m_y_cond(rho, *u)
    q = 1 + rho - (1 - rho) * u; p = (1 - u) / q; e = (1 - u * u) / q
    mf = (1 + u) * (rho * e.sum() + (1 - u) * (p.sum() - 2)) / (q * e.sum())
    err = max(err, np.abs(mf - m).max())
print("(b) fórmula de m_i en (u, ρ) contra el sistema 4×4 con ρ < 0: error máximo %.1e (3000 puntos)" % err)
# (c)
def Eu_log(l0):  # E[log W], W ~ U[l0, 1]
    return (l0 - 1 - l0 * iv.log(l0)) / (1 - l0)
def E0(l0): return 3 * Eu_log(l0) - iv.log(l0)
def cov(l0):
    EW = (1 + l0) / 2
    EWlogW = ((-iv.mpf(1) / 4) - (l0**2 / 2 * iv.log(l0) - l0**2 / 4)) / (1 - l0)
    return EWlogW - EW * Eu_log(l0)
l1 = iv.mpf('0.1165'); l2 = iv.mpf('0.2')
print("(c) E0(0,1165) = %s > 0 ; E0(1/5) + 3·(1/2)·Cov_u = %s + %s = %s < 0" % (E0(l1), E0(l2), 1.5 * cov(l2), E0(l2) + 1.5 * cov(l2)))
assert E0(l1).a > 0 and (E0(l2) + 1.5 * cov(l2)).b < 0
# E0 decreciente en (0, 0,1165]: E0'(λ0) < 0 por intervalos en cajas
ok = True
for k in range(2000):
    L = iv.mpf([mpf(k) / 2000 * mpf('0.1165') + mpf('1e-12'), mpf(k + 1) / 2000 * mpf('0.1165')])
    # derivada: d/dλ [3(λ - 1 - λ log λ)/(1-λ) - log λ]
    d = 3 * ((-iv.log(L)) * (1 - L) + (L - 1 - L * iv.log(L))) / (1 - L)**2 - 1 / L
    ok = ok and d.b < 0
print("    E0' < 0 en (0, 0,1165] (2000 cajas): %s  => E ≥ E0 ≥ E0(0,1165) > 0 si |ρ| ≤ 0,1165" % ok); assert ok
