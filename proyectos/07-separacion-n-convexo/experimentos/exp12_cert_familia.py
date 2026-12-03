"""exp12 — Certificado de Farkas global (exacto) para el miembro n = 4 de la familia de exp11,
escalado por 2 (soporte entero): X = {0:1/256, 4:49/768, 8:19/256, 12:659/768}, Y = {1:1/64, 6:55/512, 10:29/1536, 12:659/768}.
Reutiliza las funciones de exp09_pipeline.py. Guarda exp12_cert_familia_n4.json (formato de exp09, para gen_lean_general.py)."""
import sys, json
from fractions import Fraction as F
KT = sys.argv[1] if len(sys.argv) > 1 else "4"
sys.argv = ["exp09_pipeline.py", "4", "0", "12", "100", "0", KT]
src = open("exp09_pipeline.py", encoding="utf-8").read()
exec(src[:src.index("out = []")])
P = [F(0)] * 13; Q = [F(0)] * 13
P[0], P[4], P[8], P[12] = F(1, 256), F(49, 768), F(19, 256), F(659, 768)
Q[1], Q[6], Q[10], Q[12] = F(1, 64), F(55, 512), F(29, 1536), F(659, 768)
assert sum(P) == 1 and sum(Q) == 1
for k in range(1, 3): assert mom(P, k) == mom(Q, k)
print("Z infactible (grillas 8,16):", Z_infactible(P, Q, 8), Z_infactible(P, Q, 16))
c = certificado(P, Q)
print("certificado:", c if c in (None, "LPok") else ("OK val=%s subint=%d" % (float(c[3][0]), c[3][1])))
if c not in (None, "LPok"):
    lam, mu, nu, (val, nsub) = c
    json.dump([{"n": 4, "X": [str(v) for v in P], "Y": [str(v) for v in Q], "lam": [str(v) for v in lam],
                "mu": {str(k): str(v) for k, v in mu.items()}, "nu": {str(k): str(v) for k, v in nu.items()}, "val": str(val)}],
              open("exp12_cert_familia_n4.json", "w"), indent=1)
