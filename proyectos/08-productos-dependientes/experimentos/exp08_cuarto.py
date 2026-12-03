"""exp08 — Control del Corolario 4: M_3 = 1/4 si y sólo si θ1+θ2+θ3 >= -1 y θj+θk-θi <= 1 para todo i.
LP multimarginal (exp02) con n = 30 y 45 átomos; extrapolación C/n²."""
import exp02_lp_continuo as e
casos = [(0.4, 0.3, -0.2), (-0.3, -0.3, -0.3), (0.6, 0.5, 0.0), (-0.5, -0.4, -0.2), (0.99, -0.99, 0.0), (-0.99, -0.98, -0.97)]
for th in casos:
    c1 = sum(th) >= -1; c2 = all(sum(th) - 2 * th[i] <= 1 for i in range(3))
    v = [e.resolver(th, n, +1)[0] for n in (30, 45)]
    ext = v[1] + (v[1] - v[0]) * (1 / 45 ** 2) / (1 / 30 ** 2 - 1 / 45 ** 2)
    print(th, "condición:", c1 and c2, " LP 30, 45: %.5f %.5f  extrap: %.5f" % (v[0], v[1], ext), flush=True)
