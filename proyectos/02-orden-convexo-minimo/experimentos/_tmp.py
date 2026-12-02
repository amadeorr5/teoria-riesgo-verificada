from fractions import Fraction as Fr
from exp06_contraejemplo_minimo import probar, norm
def estricta(L,moda,alto,paso):
    # sube estrictamente hasta la moda y baja estrictamente despues
    ws=[]
    for j in range(L+1):
        if j==moda: ws.append(alto)
        else: ws.append(10 - paso*abs(j-moda))
    return ws
base=[(6,20),(1,50),(4,50)]  # contraejemplo (5) de exp05 con colas planas peso 1
for esc in [1,2,5,10,20,50]:
    for paso in [1]:
        ws=[]
        for moda,alto in base:
            w=[]
            for j in range(7):
                w.append(alto*esc if j==moda else esc + (6-abs(j-moda)))  # colas casi planas, estrictas
            ws.append(w)
        margs=[norm(w) for w in ws]
        ok=all(all(m[i]<m[i+1] for i in range(mo)) and all(m[i]>m[i+1] for i in range(mo,6)) for m,(mo,_) in zip(margs,base))
        mg,c=probar(margs)
        print(esc,ws,'estricta' if ok else 'NO estricta','margen',mg)
