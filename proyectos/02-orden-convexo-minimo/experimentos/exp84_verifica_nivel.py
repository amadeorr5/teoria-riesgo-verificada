"""Intento 55: re-verificación de un nivel entero (registro de exp77 con MOTOR_R5=exp83_peso o exp80_motor)
con la hay_mejora ORIGINAL de exp65.  Por clase: (a) presentes y T de la raíz iguales con la versión original y
la acelerada; (b) todo conjunto incompatible elegido en un nodo interno es incompatible con la original;
(c) conteo de hojas: todas 'Farkas exacto' y ninguna ABIERTA.  (Las hojas son certificados exactos en Q sobre
vivos(T, excl) y no usan hay_mejora.)  Uso: exp84_verifica_nivel.py c registro [procesos]"""
import sys, ast, gzip, re, time
from multiprocessing import Pool

def clase(args):
    c, x, y, conjuntos, nhojas, nfarkas, nabiertas = args
    import exp65_prueba_ciclos as M, exp67_mu_mayor_3 as E, exp76_r5_perezoso as P
    M.f2 = E.fk(c); M.MEDIA = c; M.MEDIA_SUP = c + 1
    M.SMIN = max(sum(y) - 3, sum(x)); M.SMAX = min(sum(x) + 3, sum(y))
    def raiz():
        est = M.Estado(len(x), [x, y], []); M.cerrar_presentes(est); return est, M.permitidos(est)
    est, T = raiz()
    import exp80_rapido
    est2, T2 = raiz()
    exp80_rapido.M.hay_mejora = exp80_rapido.ORIGINAL
    malos = [s for s in conjuntos if not P.es_incompatible(est, s, 5)]
    return (x, y, est.presentes == est2.presentes and T == T2, len(conjuntos), len(malos), nhojas, nfarkas, nabiertas)

if __name__ == "__main__":
    c = int(sys.argv[1]); f = sys.argv[2]; np_ = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    abrir = gzip.open if f.endswith(".gz") else open
    clases = []; actual = None
    for line in abrir(f, "rt", encoding="utf-8"):
        m = re.match(r"^[GB]\d+ x=(\(.*?\)) y=(\(.*?\)):", line)
        if m:
            actual = [c, ast.literal_eval(m.group(1)), ast.literal_eval(m.group(2)), set(), 0, 0, 0]; clases.append(actual); continue
        r = ast.literal_eval(line.strip())
        if r[1] == "nodo interno": actual[3].add(tuple(r[3]))
        else:
            actual[4] += 1; actual[5] += r[1] == "Farkas exacto"; actual[6] += r[1].startswith("ABIERTA")
    t0 = time.time(); tot = [0] * 6; ok = True
    with Pool(np_) as pool:
        for x, y, raiz_ok, nc, nm, nh, nf, na in pool.imap_unordered(clase, [tuple(a) for a in clases]):
            ok &= raiz_ok and nm == 0 and na == 0 and nf == nh
            tot = [a + b for a, b in zip(tot, (1, nc, nm, nh, nf, na))]
            if not (raiz_ok and nm == 0 and na == 0 and nf == nh):
                print("  FALLA", x, y, raiz_ok, nc, nm, nh, nf, na, flush=True)
    print("c=%d: %d clases; incompatibles distintos %d, fallas %d; hojas %d, Farkas exacto %d, ABIERTA %d; raíces iguales y todo cerrado: %s -> %s [%ds]"
          % (c, tot[0], tot[1], tot[2], tot[3], tot[4], tot[5], ok, "OK" if ok else "FALLA", time.time() - t0), flush=True)
