"""car07: control exacto del Teorema E' (anchos iguales). f(x) = x^2 + M (x)_+ (quiebre en 0).
F discreta: k-1 cúmulos en p y n-k+1 en p', todos con desplazamientos uniformes en {-1,0,1} (mismo ancho),
con a = (k-1)p + p' = 0. Acoplamiento que gana (versión discreta): los k-1 puntos de A suman -Y y los de B se mueven todos Y.
Se compara el mínimo sobre todos los acoplamientos con el mínimo sobre JM, por LP exacto con certificado dual (exp05)."""
import sys
sys.path.insert(0, '../experimentos')
from fractions import Fraction as Fr
from exp05_certificados_generales import caso

for M, casos in ((20, ((5, 3, 4), (6, 3, 4), (6, 4, 6))), (100, ((6, 4, 6),)), (1000, ((6, 4, 6),))):
  def f(x, M=M): return x * x + M * max(Fr(0), x)
  print(f"f(x) = x^2 + {M} x_+")
  for n, k, pp in casos:
      p = Fr(-pp, k - 1)
      assert (k - 1) * p + pp == 0
      va = {p + d: Fr(k - 1, 3 * n) for d in (-1, 0, 1)}
      for d in (-1, 0, 1): va[pp + d] = va.get(pp + d, 0) + Fr(n - k + 1, 3 * n)
      vals = sorted(va); prob = [va[v] for v in vals]
      A = caso(n, vals, prob, f, [k], False); J = caso(n, vals, prob, f, [k], True)
      print(f"n={n} k={k} soporte={[str(v) for v in vals]} p={[str(x) for x in prob]}")
      print(f"  todos: {A['vP']} cert={A['ok']}   JM: {J['vP']} cert={J['ok']}   brecha={J['vP'] - A['vP']}", flush=True)
