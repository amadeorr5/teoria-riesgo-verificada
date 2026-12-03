"""Intento 55: re-verificación de un registro de exp80 con la hay_mejora ORIGINAL de exp65 (sin exp80).
En exp78 hay_mejora sólo interviene en (a) la raíz: cierre de presentes y tipos permitidos T, y (b) los
conjuntos incompatibles de R5 (que dependen sólo del conjunto y de los presentes de la raíz). Las hojas son
certificados de Farkas exactos sobre vivos(T, excl), que no usan hay_mejora.  Se chequea:
  (a) T y presentes con la versión original = los de la versión acelerada;
  (b) cada conjunto incompatible distinto del registro es incompatible con la versión original.
Vale igual para registros de exp83 (misma estructura: sólo cambia el orden de ramificación).
Uso: exp82_verifica.py c "x;y" registro(.txt|.txt.gz)"""
import sys, gzip, ast, time
import exp65_prueba_ciclos as M, exp67_mu_mayor_3 as E
import exp76_r5_perezoso as P

c = int(sys.argv[1]); xs, ys = sys.argv[2].split(";")
x = tuple(int(v) for v in xs.split(",")); y = tuple(int(v) for v in ys.split(","))
M.f2 = E.fk(c); M.MEDIA = c; M.MEDIA_SUP = c + 1
M.SMIN = max(sum(y) - 3, sum(x)); M.SMAX = min(sum(x) + 3, sum(y))

def raiz():
    est = M.Estado(len(x), [x, y], []); M.cerrar_presentes(est)
    return est, M.permitidos(est)

t0 = time.time()
est, T = raiz()
import exp80_rapido   # a partir de acá M.hay_mejora es la acelerada
est2, T2 = raiz()
exp80_rapido.M.hay_mejora = exp80_rapido.ORIGINAL   # se vuelve a la original para (b)
print("(a) presentes iguales:", est.presentes == est2.presentes, "| T igual:", T == T2, "| |T| =", len(T), "[%ds]" % (time.time() - t0), flush=True)
S = set()
abrir = gzip.open if sys.argv[3].endswith(".gz") else open
for line in abrir(sys.argv[3], "rt", encoding="utf-8"):
    if "'nodo interno'" in line:
        S.add(tuple(ast.literal_eval(line.strip())[3]))
malos = 0
for k, s in enumerate(sorted(S)):
    if not P.es_incompatible(est, s, 5): malos += 1; print("  NO incompatible con la original:", s, flush=True)
    if (k + 1) % 50 == 0: print("  %d/%d chequeados, fallas %d [%ds]" % (k + 1, len(S), malos, time.time() - t0), flush=True)
print("(b) conjuntos incompatibles distintos: %d, confirmados con la versión original: %d, fallas: %d [%ds]" % (len(S), len(S) - malos, malos, time.time() - t0), flush=True)
