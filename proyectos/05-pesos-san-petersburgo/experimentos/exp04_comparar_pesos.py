"""exp04 — Comparación general S_theta <=_st S_phi (conjetura de refinamiento, TEOREMA.md §5).

Para cada par (theta, phi) se evalúa D(y) = P(S_theta >= y) - P(S_phi >= y) en todos los átomos y de
S_theta y de S_phi con y <= YMAX (exacto). S_theta <=_st S_phi (hasta YMAX) <=> D(y) <= 0 en todos.
(El sup de D se alcanza en átomos de S_theta, porque D es continua por izquierda y sólo sube en esos átomos.)
Se reporta si cada dirección "pasa" hasta YMAX y el primer átomo que la refuta.
"""
from fractions import Fraction as F
from itertools import product
from sp import prob_menor

YMAX = 2 ** 9


def atomos(theta, ymax):
    J = {}
    out = set()
    rangos = []
    for t in theta:
        js = []
        j = 1
        while t * 2 ** j <= ymax:
            js.append(t * 2 ** j); j += 1
        rangos.append(js)
    for combo in product(*rangos):
        s = sum(combo)
        if s <= ymax:
            out.add(s)
    return sorted(out)


def P_ge(theta, y):
    return 1 - prob_menor(theta, y)


def domina(theta, phi):
    """¿S_theta <=_st S_phi hasta YMAX? devuelve (True, None) o (False, y testigo)."""
    for y in atomos(theta, YMAX):
        if P_ge(theta, y) > P_ge(phi, y):
            return False, y
    return True, None


PARES = [
    # refinamiento (phi se obtiene de theta partiendo pesos en mitades): debe dominar
    ((F(3, 4), F(1, 4)), (F(3, 8), F(3, 8), F(1, 4))),
    ((F(1, 2), F(1, 2)), (F(1, 2), F(1, 4), F(1, 4))),
    ((F(2, 3), F(1, 3)), (F(1, 3), F(1, 3), F(1, 3))),
    ((F(3, 5), F(2, 5)), (F(3, 10), F(3, 10), F(2, 5))),
    # misma masa por clase de fase, sin refinamiento en ninguna dirección: conjetura "ninguno domina"
    ((F(3, 8), F(3, 8), F(1, 4)), (F(3, 4), F(1, 8), F(1, 8))),
    ((F(1, 3), F(1, 3), F(1, 3)), (F(2, 3), F(1, 6), F(1, 6))),
    ((F(3, 5), F(1, 5), F(1, 5)), (F(3, 10), F(3, 10), F(2, 5))),
    # distinta masa por clase de fase: por el Teorema 4, ninguno domina
    ((F(2, 3), F(1, 3)), (F(1, 2), F(1, 2))),
    ((F(3, 5), F(2, 5)), (F(1, 2), F(1, 2))),
    ((F(1, 3), F(1, 3), F(1, 3)), (F(1, 2), F(1, 4), F(1, 4))),
]

if __name__ == "__main__":
    for th, ph in PARES:
        a = domina(th, ph)
        b = domina(ph, th)
        print([str(x) for x in th], "vs", [str(x) for x in ph],
              "| theta<=phi:", a[0], "(testigo y=%s)" % a[1] if a[1] is not None else "",
              "| phi<=theta:", b[0], "(testigo y=%s)" % b[1] if b[1] is not None else "")
