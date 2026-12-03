# 08 — Productos de variables dependientes: el caso de signos

Etiquetas: [D] demostrado en papel, [L] Lean, [N] numérico, [C] conjetura.

## Teorema 1 (marginales de signo) [D, N]

Sean $X_i\in\{-c_i,c_i\}$, con $c_i>0$ y $q_i=P(X_i<0)$, para $i=1,\dots,d$. Para $S\subset[d]$ sea $g(S)=\sum_{i\in S}(1-q_i)+\sum_{i\notin S}q_i$. Entonces
$$M_d=\prod_ic_i\,\big(1-2\delta_{\rm impar}\big),\qquad m_d=-\prod_ic_i\,\big(1-2\delta_{\rm par}\big),$$
con $\delta_{\rm impar}=\max\big(0,\max_{|S|\ \rm impar}(1-g(S))\big)$ y $\delta_{\rm par}=\max\big(0,\max_{|S|\ \rm par}(1-g(S))\big)$.

*Prueba (para $M_d$; el caso de $m_d$ es igual cambiando la paridad).*
1. **Reducción.** Sea $T=\{i:X_i<0\}$, el conjunto aleatorio de signos negativos. Entonces $\prod X_i=\prod c_i\,(-1)^{|T|}$, así que $E\prod X_i=\prod c_i\,(1-2P(|T|\text{ impar}))$. Hay que minimizar $P(|T|\text{ impar})$ entre las leyes de $T$ con $P(i\in T)=q_i$.
2. **Cota inferior.** Sea $S$ con $|S|$ impar.
   - Para todo $T$, $1-|T\triangle S|\le\mathbf 1\{|T|\text{ impar}\}$: si $|T|$ es par, $|T\triangle S|$ es impar y por lo tanto $\ge1$; si $|T|$ es impar, $1-|T\triangle S|\le1$.
   - Tomando esperanza, y usando $E|T\triangle S|=\sum_{i\in S}(1-q_i)+\sum_{i\notin S}q_i=g(S)$, queda $P(|T|\text{ impar})\ge1-g(S)$.
3. **A lo sumo un $S$ está violado.** Si $S\ne S'$ son ambos impares, $|S\triangle S'|\ge2$. Además $g(S)+g(S')\ge|S\triangle S'|$, porque cada $i\in S\triangle S'$ aporta $(1-q_i)+q_i=1$ y los demás aportan algo $\ge0$. Entonces $(1-g(S))+(1-g(S'))\le0$.
4. **Construcción.** Si $\delta:=\delta_{\rm impar}=0$, entonces $q$ está en el politopo $\operatorname{conv}\{\mathbf 1_T:|T|\text{ par}\}$, que (Jeroslow 1975) es $\{x\in[0,1]^d:\ 1-g_x(S)\le0\ \forall|S|\text{ impar}\}$, y hay una ley soportada en conjuntos pares. Si $\delta>0$ y $\delta<1$, sea $S$ el único conjunto violado y sea $q'=(q-\delta\mathbf 1_S)/(1-\delta)$.
   - Se cumple $q'\in[0,1]^d$, porque $g(S)\ge1-q_i$ para $i\in S$ y $g(S)\ge q_i$ para $i\notin S$.
   - La cuenta da $(1-\delta)\,g_{q'}(S')=g(S')-\delta|S\triangle S'|$.
   - Con $S'=S$ queda $g_{q'}(S)=1$.
   - Con $S'\ne S$ impar y $k=|S\triangle S'|\ge2$: por el punto 3, $g(S')\ge k-g(S)=k-1+\delta$. Entonces $g_{q'}(S')=\frac{g(S')-\delta k}{1-\delta}\ge\frac{k-1+\delta-\delta k}{1-\delta}$, y como $(k-1+\delta-\delta k)-(1-\delta)=(k-2)(1-\delta)\ge0$, resulta $g_{q'}(S')\ge1$.
   - Entonces $q'$ está en el politopo par.
   - La ley $\delta\cdot\delta_{T=S}+(1-\delta)\cdot(\text{ley par con marginales }q')$ tiene marginales $q$ y $P(|T|\text{ impar})=\delta$.

   Si $\delta=1$, entonces $q=\mathbf 1_S$ y $T=S$ casi seguro. $\square$

Verificación [N]: `experimentos/exp01_signos.py` compara la fórmula con el LP en 3000 casos, con $d=2,\dots,6$ y $q$ racionales al azar: 0 diferencias.

## Observaciones sobre el caso continuo [N]
- Densidades lineales del Ej. 1 del paper (`exp02`, LP multimarginal con $n=10,20,30$ átomos por marginal):

| θ | M₃ (LP, n = 30) | m₃ (LP, n = 30) | BRA del paper |
|---|---|---|---|
| (−0,99; −0,98; −0,97) | ≈ 0,184 | ≈ −0,249 | M ≈ 0,18 |
| (0,99; −0,99; 0) | ≈ 0,239 | ≈ −0,239 | ±0,24 |

- Si se dejan los módulos comonótonos y se aplica el Teorema 1 nivel a nivel, salen valores mucho peores: $M\ge-0{,}089$ y $M\ge0{,}101$. Con falla de paridad, el óptimo rompe la comonotonía de los módulos.
- Estructura del plan óptimo con $\theta=(-0{,}99;-0{,}98;-0{,}97)$: tres "patas", y en cada una dos coordenadas negativas van juntas (comonótonas) mientras la tercera, positiva, va en sentido contrario. Primera conjetura: el óptimo continuo está soportado en esas tres patas. **Es falsa** (ver abajo).

### Caso θ = −1 (densidad $(1-x)/2$, marginales idénticas), $d=3$
- **Conjetura de tres patas** (`exp03_tres_patas.py`). $K$ uniforme en $\{1,2,3\}$, $U\sim U[0,\tfrac23]$, las dos coordenadas $\ne K$ valen $Q(U)$ y $X_K=Q(1-U/2)$, con $Q(u)=1-2\sqrt{1-u}$. Las marginales salen bien y el valor es exacto: $\tfrac32\int_0^{2/3}Q(u)^2Q(1-u/2)\,du=\tfrac{3\sqrt2}{2}\arcsin\!\sqrt{2/3}-\tfrac{16\sqrt3}{15}\approx0{,}1790117$.
- **El certificado dual falla [N].** Las condiciones de primer orden $\varphi'(x_i)=\prod_{j\ne i}x_j$ sobre las patas determinan $\varphi'$ en todo $[-1,1]$ (cada $x$ está en alguna pata), así que el potencial candidato es único salvo constante. Con ese $\varphi$, $\varphi(x)+\varphi(y)+\varphi(z)-xyz$ vale $0$ sobre las patas (hasta $10^{-8}$), pero baja a $\approx-8{,}6\cdot10^{-4}$ en $(-0{,}126;-0{,}127;-0{,}345)$, cerca del punto de unión $(c,c,c)$ con $c=1-2/\sqrt3$. No hay certificado: las tres patas no son óptimas.
- **Mejora explícita [N]** (`exp04_dos_fases.py`). Se usan las patas sólo para $u\in[0,s]$ y en el bloque restante (cuantiles $[s,1-s/2]$, donde las tres coordenadas son $\lesssim0$) se resuelve un LP con 40 celdas de cuantil. El valor de ese LP es exactamente $E[XYZ]$ de un plan continuo válido (acoplamiento independiente dentro de las celdas), así que da cotas inferiores: $M_3\ge0{,}179019$ ($s=0{,}45$), $0{,}179023$ ($s=0{,}5$), $0{,}179024$ ($s=0{,}52$). Todas superan a $0{,}1790117$. El LP completo con $n=20,40,60$ da $0{,}17683$, $0{,}17846$, $0{,}17877$. Con un ajuste $C/n^2$ eso extrapola a $\approx0{,}17902$.
- **Estructura del bloque [N].** En el plan del LP ($n=60$), los puntos del bloque tienen producto casi constante ($|xyz|\approx0{,}0056$–$0{,}0061$) más una "cola" del tipo $(a,a',\varepsilon)$ con $a\approx a'$ y $\varepsilon\approx0$. Minimizar $E|X||Y||Z|$ es minimizar $E\exp(L_1+L_2+L_3)$ con $L=\log|X|$, de densidad monótona.
- **Conjetura refinada [C].** El óptimo tiene tres patas $(a,a,b)$ con $b>0$ y, en el bloque negativo, la estructura de Wang–Wang para minimizar $E f(\text{suma})$ con $f$ convexa y densidades monótonas: un centro con suma $L_1+L_2+L_3$ constante (producto constante, que da $\varphi(x)=\kappa\log|x|+$cte allí) y una cola con una coordenada cerca de $0$ y dos iguales. El corte $s$ y la constante son incógnitas. La certificación dual queda pendiente. La mejora es chica (≈$10^{-5}$): para los valores reportados en el paper no cambia nada, pero sí cambia la descripción exacta del óptimo.
