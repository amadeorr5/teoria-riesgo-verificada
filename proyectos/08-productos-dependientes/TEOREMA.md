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
- **Conjetura refinada [C].** El óptimo tiene tres patas $(a,a,b)$ con $b>0$ y, en el bloque negativo, la estructura de Wang–Wang. **Probada en el Teorema 2.** El corte de las patas no está en $b=0$: está en $\beta<0$.

## Teorema 2 (valor exacto de $M_3$ con θ = −1) [D, N]

**Notación.** $X_1,X_2,X_3$ tienen densidad $f(x)=(1-x)/2$ en $[-1,1]$. Su cuantil es $Q(u)=1-2\sqrt{1-u}$. Se definen:
- $E(s)=3\,E[\log|X|\mid Q(s)\le X\le Q(1-s/2)]-2\log|Q(s)|-\log|Q(1-s/2)|$, para $s\in(\tfrac12,\tfrac23)$;
- $s^*$, una raíz de $E$ en ese intervalo. Hay un cambio de signo certificado en aritmética de intervalos en $[0{,}5524369317662;\ 0{,}5524369317663]$, así que $s^*\approx0{,}55243693$;
- $\alpha=Q(s^*)\approx-0{,}338003$, $\beta=Q(1-s^*/2)\approx-0{,}0511298$ y $\kappa=\alpha^2|\beta|\approx0{,}00584138$.

**Enunciado.** 
$$M_3:=\sup E[X_1X_2X_3]=\tfrac32\int_0^{s^*}Q(u)^2\,Q(1-u/2)\,du-\kappa\,(1-\tfrac32 s^*)\approx0{,}1790246689.$$
Además, el supremo se alcanza.

**Plan óptimo (cota inferior).**
- *Patas.* Con masa $\tfrac32 s^*$: se elige $K$ uniforme en $\{1,2,3\}$ y $U\sim U[0,s^*]$. Las coordenadas $\ne K$ valen $Q(U)$ y $X_K=Q(1-U/2)$.
- *Bloque.* Con masa $1-\tfrac32 s^*$: un acoplamiento de la ley condicional $X\mid X\in[\alpha,\beta]$ en el que $\log|X_1|+\log|X_2|+\log|X_3|=\log\kappa$, es decir, $X_1X_2X_3=-\kappa$.
- *El bloque existe.* $L=\log|X|$ condicionada al bloque tiene densidad $\propto e^{l}(1+e^{l})$, creciente, en $[\log|\beta|,\log|\alpha|]$. La ecuación $E(s^*)=0$ dice que su media es exactamente $\log|\alpha|-\tfrac13(\log|\alpha|-\log|\beta|)$, el extremo de la condición de Wang y Wang (2011, *J. Multivariate Anal.* 102, Thm. 2.4): una ley con densidad monótona en un intervalo acotado es 3-completamente mezclable si y sólo si su media está en $[a+\tfrac{b-a}3,\ b-\tfrac{b-a}3]$. **[a verificar el enunciado exacto en la fuente]**
- *Marginales.* La coordenada $i$ cae en el cuantil bajo $[0,s^*]$ con densidad $\tfrac23\cdot\tfrac32 s^*/s^*=1$ y en el alto $[1-s^*/2,1]$ con densidad $\tfrac13\cdot\tfrac32 s^*\cdot\tfrac2{s^*}=1$. El bloque cubre el resto.

**Potencial dual (cota superior).** $\varphi$ es $C^1$, con
$$\varphi'(x)=\begin{cases}x\bigl(1-\sqrt{(1+x)(3-x)/2}\bigr)=x\,b(x), & -1\le x\le\alpha,\\ -\kappa/x, & \alpha\le x\le\beta,\\ \bigl(1-2\sqrt{1-(1-x)^2/2}\bigr)^2=a(x)^2, & \beta\le x\le1,\end{cases}$$
y la constante se fija con $2\varphi(-1)+\varphi(1)=1$. Aquí $b(x)=Q(1-F(x)/2)$ es la pareja de $x$ en su pata y $a(x)$ es la inversa.
- $\varphi'$ es continua: en $\alpha$, $\alpha b(\alpha)=\alpha\beta=-\kappa/\alpha$; en $\beta$, $a(\beta)^2=\alpha^2=-\kappa/\beta$.
- $\varphi'$ es estrictamente creciente de $-1$ a $1$, y se anula sólo en $x_0=1-\sqrt2$.
  - En $[-1,x_0]$ vale $b\ge0$, $b'<0$ y $x<0$.
  - En $[x_0,\alpha]$ se verifica $b+xb'>0$ por intervalos (`exp05`, (b)).
  - En el bloque, $\kappa/x^2>0$.
  - En $[\beta,1]$, $a<0$ y $a'\le0$.
- Sea $g(x,y,z)=\varphi(x)+\varphi(y)+\varphi(z)-xyz$. Si $g\ge0$ en $[-1,1]^3$, entonces $E[X_1X_2X_3]\le3E\varphi(X)$ para todo acoplamiento.

**Prueba de que $g\ge0$.**
1. **Los mínimos son críticos.** $g$ es $C^1$ y alcanza su mínimo en el cubo. Si un minimizador tiene $x=1$, entonces $\partial_xg=1-yz\le0$, así que $yz=1$ y vale $\varphi'(x)=yz$. Lo mismo con $x=-1$, donde $\partial_x g=-1-yz\ge0$. Por lo tanto, todo minimizador cumple $\varphi'(x)=yz$, $\varphi'(y)=xz$ y $\varphi'(z)=xy$.
2. **Una coordenada nula.** Si $x=0$, entonces $\varphi'(y)=\varphi'(z)=0$, así que $y=z=x_0$. Además se cumple $\varphi'(0)=a(0)^2=x_0^2$. Ese punto, $(0,x_0,x_0)$, está en una pata ($u=\tfrac12<s^*$).
3. **Ninguna coordenada nula.** Con $\psi(x)=x\varphi'(x)$, el sistema equivale a $\psi(x)=\psi(y)=\psi(z)=xyz=:P$. La forma de $\psi$:
   - es estrictamente decreciente de $1$ a $-\kappa$ en $[-1,\alpha]$ (en $[-1,x_0]$ es producto de $x^2$ y $b\ge0$, ambos decrecientes; en $[x_0,\alpha]$, por intervalos);
   - vale $-\kappa$ constante en $[\alpha,\beta]$;
   - es estrictamente creciente de $-\kappa$ a $1$ en $[\beta,1]$ (para $x\ge0$ es inmediato; en $[\beta,0]$, por intervalos).

   Entonces $P\in[-\kappa,1]$.
   - Si $P=-\kappa$, las tres coordenadas están en $[\alpha,\beta]$ con producto $-\kappa$: es la superficie $S$ del bloque.
   - Si $P>-\kappa$, cada coordenada es $l(P)\in[-1,\alpha)$ o $r(P)\in(\beta,1]$. Como $\psi(l)=l^2b(l)$ y $\psi(b(l))=b(l)\,l^2$, se tiene $r(P)=b(l(P))$. Los tipos posibles son:
     - $(l,l,r)$: el producto es $l^2r=P$ automáticamente, así que son las **patas**.
     - $(l,r,r)$: necesita $lr^2=l^2r$, imposible con $l<r$ no nulos.
     - $(l,l,l)$: necesita $\varphi'(l)=l^2$, es decir $3l^2-6l-1=0$, o sea $l=1-2/\sqrt3>\alpha$. Imposible.
     - $(r,r,r)$: necesita $a(r)^2=r^2$, y como $a(r)\le\alpha<\beta\le r$, $a(r)=-r$, es decir $3r^2-2r-1=0$. La única raíz en $[\beta,1]$ es $r=1$, lo que da el punto $(1,1,1)$.
4. **Valores.** $g$ tiene gradiente nulo sobre cada pata y sobre $S$. Todas esas piezas son conexas y pasan por $(\alpha,\alpha,\beta)$, y $g(-1,-1,1)=0$. Por lo tanto, $g=0$ en todas ellas. En $(1,1,1)$, $g=2\int_{-1}^1\varphi'>1{,}13$, por una suma inferior rigurosa (`exp05`, (c)).

   Entonces $\min g=0$, y $\varphi$ es un certificado dual.

**Igualdad.** El plan está soportado en $\{g=0\}$, así que $E[X_1X_2X_3]=3E\varphi$. Las cotas primal y dual coinciden, y eso es $M_3$. $\square$

**Verificación [N].** `exp05_certificado_theta_menos1.py`, con salida en `exp05_salida.txt`:
- el cambio de signo de $E$;
- los signos por intervalos en $[x_0,\alpha]$ y $[\beta,0]$, que dan cotas inferiores de $0{,}164$, $0{,}038$ y $0{,}060$;
- $g(1,1,1)\ge1{,}1307$;
- $V(s^*)=3E\varphi$ con 40 dígitos.

El LP completo extrapola a $\approx0{,}17902$ y la cota de dos fases de `exp04` da $0{,}179024$. Ambos son consistentes con el valor del teorema.

Por qué es [D, N]: la parte lógica es una demostración, pero los signos en dos tramos cortos y la ubicación de $s^*$ se verifican por aritmética de intervalos en Python (mpmath.iv), no en Lean. La referencia de Wang–Wang queda **a verificar**.

**Comentario.** Lo que ve el paper con su BRA ($M\approx0{,}18$) es este óptimo. La estructura exacta es nueva respecto de lo que conozco: tres patas comonótono-antimonótonas, más un bloque negativo de producto constante. Coincide con la estructura de Wang–Wang para la minimización convexa con densidades monótonas, aplicada a $\log|X|$.

### θ general (marginales idénticas con densidad $(1+\theta x)/2$) [N, C]
`exp06_theta_general.py` busca la misma estructura: patas hasta $s^*$, más un bloque de producto constante con $E(s^*)=0$ y $\beta<0$.

| θ | $s^*$ | $V(s^*)$ | LP $n=30$; $40$ | extrapolación $C/n^2$ |
|---|---|---|---|---|
| −0,9 | 0,58571 | 0,204135 | 0,20310; 0,20355 | 0,20412 |
| −0,7 | 0,65478 | 0,236811 | 0,23580; 0,23624 | 0,23681 |
| −0,5 | no hay raíz | — | 0,24813; 0,24854 | 0,24906 |
| −0,3 | no hay raíz | — | 0,24915; 0,24953 | 0,25001 |

**[C]** Para θ cerca de −1 (al menos hasta −0,7) el óptimo tiene la misma forma. La prueba del Teorema 2 se transporta tal cual siempre que valgan los chequeos de signo de ψ y φ' y el de los puntos críticos extra; eso falta hacerlo θ por θ, o en forma uniforme. Para θ ≥ −0,5 la estructura cambia: el bloque deja de existir antes de que $E$ se anule, y el LP extrapola a ≈ 1/4. Falta describir ese régimen y el caso de marginales distintas (las θ del paper).
