"""Experimento 28 (intento 8): ¿qué familia de desigualdades de conteo caracteriza la factibilidad de
S ∈ {c,c+1} con pmf decrecientes?  Familia de intervalos: para cada i un intervalo de niveles
I_i = {s_i+1, ..., s_i+k_i} (k_i = 0: vacío). Funcional: sum_i E min((X_i - s_i)_+, k_i).
Cotas m(I), M(I) = min/max del funcional sobre patrones x con sum x in {c,c+1}.
Se compara "todas las desigualdades de intervalos valen" con la factibilidad del LP."""
import itertools, random, sys
import exp22_mezcla_discreta as E
rng = random.Random(21)
def intervalos(L): return [(0, 0)] + [(s, k) for s in range(L) for k in range(1, L - s + 1)]
def chequeo(ms, c, familia):
    Ls = [len(m) - 1 for m in ms]
    pats = [x for x in itertools.product(*[range(L + 1) for L in Ls]) if sum(x) in (c, c + 1)]
    if not pats: return False
    for I in itertools.product(*[familia(L) for L in Ls]):
        g = lambda i, x: min(max(x - I[i][0], 0), I[i][1])
        vals = [sum(g(i, xi) for i, xi in enumerate(x)) for x in pats]
        e = sum(sum(v * g(i, j) for j, v in enumerate(m)) for i, m in enumerate(ms))
        if e < min(vals) - 1e-9 or e > max(vals) + 1e-9: return False
    return True
def dec(L):
    w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True); return [x / sum(w) for x in w]
def cualquiera(L):
    w = [rng.randint(1, 30) for _ in range(L + 1)]; return [x / sum(w) for x in w]
if __name__ == "__main__":
  for nombre, gen in [("decrecientes", dec), ("cualquiera", cualquiera)]:
      tab = {}
      for it in range(250):
          n = rng.choice([2, 3]); ms = [gen(rng.randint(1, 4)) for _ in range(n)]
          mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(mu)
          k = (E.alcanzable(ms, c), chequeo(ms, c, intervalos)); tab[k] = tab.get(k, 0) + 1
      print(nombre, "(alcanzable, intervalos_ok):", tab)
