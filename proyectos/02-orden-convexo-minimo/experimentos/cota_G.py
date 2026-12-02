"""Cota inferior explícita G en orden convexo ("colas excluyentes + cuerpo en dos enteros").

tau(k) = sum_i P(X_i >= k).  Para un umbral T, G_T es la ley que
  - para j >= T pone P(G = j) = tau(j) - tau(j+1)          (colas mutuamente excluyentes)
  - pone el resto de la masa, r = 1 - tau(T), en {T-2, T-1} con la media que falta.
G_T es una ley válida si las dos masas del cuerpo quedan en [0, r].

Lema (demostración en BITACORA): si G_T es válida, G_T <=cx S para TODA suma S = X_1+...+X_n
con esas marginales (X_i >= 0 enteras). Por lo tanto: si G_T es alcanzable, es el mínimo.
"""
from fractions import Fraction as Fr


def colas(margs):
    K = max(len(m) for m in margs) * len(margs) + 2
    return [sum(sum(Fr(v) for j, v in enumerate(m) if j >= k) for m in margs) for k in range(K + 1)]


def leyes_G(margs):
    """Lista de (T, ley) válidas, con ley dict valor -> Fraction."""
    tau = colas(margs)
    mu = sum(sum(j * Fr(v) for j, v in enumerate(m)) for m in margs)
    K = len(tau) - 1
    out = []
    for T in range(2, K + 1):
        r = 1 - tau[T]
        cola_media = T * tau[T] + sum(tau[j] for j in range(T + 1, K + 1))
        resto = mu - cola_media
        b = resto - (T - 2) * r          # masa en T-1
        a = r - b                        # masa en T-2
        if r < 0 or a < 0 or b < 0:
            continue
        ley = {}
        if a: ley[T - 2] = a
        if b: ley[T - 1] = b
        for j in range(T, K + 1):
            q = tau[j] - (tau[j + 1] if j + 1 <= K else 0)
            if q: ley[j] = q
        out.append((T, ley))
    return out


def stoploss(ley, k):
    return sum(w * max(s - k, 0) for s, w in ley.items())


def leyes_G2(margs):
    """Versión de dos lados (soportes finitos). Para cada c, ley con
      - cuerpo en {c, c+1};
      - cola superior excluyente: para j >= c+2, P(S=j) = sum_i P(X_i = j - (A - a_i)), a_i = mín. del soporte;
      - cola inferior excluyente: para j <= c-1, P(S=j) = sum_i P(X_i = j - (B - b_i)), b_i = máx. del soporte.
    Válida si las masas del cuerpo quedan >= 0. Devuelve lista de (c, ley)."""
    n = len(margs)
    ps = [[Fr(v) for v in m] for m in margs]
    a = [next(j for j, v in enumerate(p) if v) for p in ps]
    b = [max(j for j, v in enumerate(p) if v) for p in ps]
    A, B = sum(a), sum(b)
    mu = sum(sum(j * v for j, v in enumerate(p)) for p in ps)
    out = []
    for c in range(A, B):
        ley = {}
        for i, p in enumerate(ps):
            for x, v in enumerate(p):
                if not v: continue
                s_up = x + A - a[i]
                s_lo = x + B - b[i]
                if s_up >= c + 2:
                    ley[s_up] = ley.get(s_up, 0) + v
                if s_lo <= c - 1:
                    ley[s_lo] = ley.get(s_lo, 0) + v
        r = 1 - sum(ley.values())
        resto = mu - sum(s * w for s, w in ley.items())
        m1 = resto - c * r       # masa en c+1
        m0 = r - m1              # masa en c
        if r < 0 or m0 < 0 or m1 < 0:
            continue
        if m0: ley[c] = ley.get(c, 0) + m0
        if m1: ley[c + 1] = ley.get(c + 1, 0) + m1
        out.append((c, ley))
    return out
