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
- *El bloque existe.* $L=\log|X|$ condicionada al bloque tiene densidad $\propto e^{l}(1+e^{l})$, creciente, en $[\log|\beta|,\log|\alpha|]$. La ecuación $E(s^*)=0$ dice que su media es exactamente $\log|\alpha|-\tfrac13(\log|\alpha|-\log|\beta|)$, el extremo de la condición de Wang y Wang (2011, *J. Multivariate Anal.* 102, Thm. 2.4 y Cor. 2.9; numeración cotejada con el preprint de mayo de 2011). El Cor. 2.9 cubre una densidad creciente en $[a,b]$ con media $\le b-\tfrac{b-a}n$ y da que es $n$-completamente mezclable, y la Observación 2.3 agrega la necesidad. Acá $n=3$ y la media está justo en el extremo.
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
1. **Los mínimos son críticos.** $g$ es $C^1$ y alcanza su mínimo en el cubo. Si un minimizador tiene $x=1$, entonces $\partial_xg=1-yz\le0$, así que $yz=1$ y vale $\varphi'(x)=yz$. Lo mismo con $x=-1$, donde $\partial_x g=-1-yz\ge0$. Por lo tanto, todo minimizador cumple $\varphi'(x)=yz$, $\varphi'(y)=xz$ y $\varphi'(z)=xy$. En particular, como $\varphi'(\pm1)=\pm1$ ($\varphi'(-1)=-b(-1)=-Q(1)=-1$, $\varphi'(1)=a(1)^2=Q(0)^2=1$), un minimizador con alguna coordenada en $\pm1$ tiene las otras dos en $\pm1$: sólo quedan las esquinas con paridad par, $(1,1,1)$ y las permutaciones de $(-1,-1,1)$. Estas últimas son extremos de patas, con $g=0$; $(1,1,1)$ se trata en el paso 4.
2. **Coordenadas nulas.** Dos coordenadas nulas son imposibles: si $x=y=0$, entonces $\varphi'(x)=yz=0$, pero $\varphi'(0)=x_0^2\neq0$. Si sólo $x=0$, entonces $\varphi'(y)=xz=0$ y $\varphi'(z)=0$, así que $y=z=x_0$, el único cero de $\varphi'$. Se verifica $\varphi'(0)=a(0)^2=x_0^2=yz$. El punto $(0,x_0,x_0)$ está en la pata con $u=\tfrac12<s^*$, porque $Q(\tfrac12)=x_0$ y $Q(\tfrac34)=0$.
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
4. **Valores.** $g$ tiene gradiente nulo sobre cada pata y sobre $S$. Todas esas piezas son conexas y pasan por $(\alpha,\alpha,\beta)$, y $g(-1,-1,1)=0$. Por lo tanto, $g=0$ en todas ellas. En $(1,1,1)$, $g>0$ por el argumento de la diagonal del Teorema 3 (A), que es analítico. Como control independiente, $g(1,1,1)=2\int_{-1}^1\varphi'\ge1{,}09$ por una suma inferior por intervalos que no usa $\alpha$ ni $\beta$ (`exp05`, (c)).

   Entonces $\min g=0$, y $\varphi$ es un certificado dual.

**Igualdad.** El plan está soportado en $\{g=0\}$, así que $E[X_1X_2X_3]=3E\varphi$. Las cotas primal y dual coinciden, y eso es $M_3$. $\square$

**Verificación [N].** `exp05_certificado_theta_menos1.py`, con salida en `exp05_salida.txt`:
- el cambio de signo de $E$;
- los signos por intervalos en $[x_0,\alpha]$ y $[\beta,0]$, con encierros por intervalos de $\alpha$ y $\beta$ obtenidos del corchete de $s^*$ (no valores puntuales). Con la subdivisión usada (2000 celdas) las cotas inferiores son $0{,}164$, $0{,}038$ y $0{,}060$; esos márgenes dependen de la subdivisión;
- $g(1,1,1)\ge1{,}0927$ (control);
- $V(s^*)=3E\varphi$ con 40 dígitos.

El LP completo extrapola a $\approx0{,}17902$ y la cota de dos fases de `exp04` da $0{,}179024$. Ambos son consistentes con el valor del teorema.

Por qué es [D, N]: la parte lógica es una demostración, pero los signos en dos tramos cortos y la ubicación de $s^*$ se verifican por aritmética de intervalos en Python (mpmath.iv), no en Lean. La referencia de Wang–Wang fue cotejada (ver arriba).

**Comentario.** Lo que ve el paper con su BRA ($M\approx0{,}18$) es este óptimo. No encontré esta descripción exacta del óptimo (tres patas comonótono-antimonótonas más un bloque negativo de producto constante) en lo que revisé: Blier-Wong y Chen dan el valor por BRA, y el trabajo sobre coskewness bajo incertidumbre de dependencia (arXiv:2303.17266) trata otros casos. No hice una búsqueda exhaustiva, así que la novedad queda como **probable, no confirmada**. La estructura coincide con la estructura de Wang–Wang para la minimización convexa con densidades monótonas, aplicada a $\log|X|$.

### θ general (marginales idénticas con densidad $(1+\theta x)/2$) [N, C]
*(Exploración inicial, superada por el Teorema 3 y el Corolario 4. Se deja como registro.)*

`exp06_theta_general.py` busca la misma estructura: patas hasta $s^*$, más un bloque de producto constante con $E(s^*)=0$ y $\beta<0$.

| θ | $s^*$ | $V(s^*)$ | LP $n=30$; $40$ | extrapolación $C/n^2$ |
|---|---|---|---|---|
| −0,9 | 0,58571 | 0,204135 | 0,20310; 0,20355 | 0,20412 |
| −0,7 | 0,65478 | 0,236811 | 0,23580; 0,23624 | 0,23681 |
| −0,5 | no hay raíz | — | 0,24813; 0,24854 | 0,24906 |
| −0,3 | no hay raíz | — | 0,24915; 0,24953 | 0,25001 |

**[C]** Para θ cerca de −1 (al menos hasta −0,7) el óptimo tiene la misma forma. La prueba del Teorema 2 se transporta tal cual siempre que valgan los chequeos de signo de ψ y φ' y el de los puntos críticos extra; eso falta hacerlo θ por θ, o en forma uniforme. Para θ ≥ −0,5 la estructura cambia: el bloque deja de existir antes de que $E$ se anule, y el LP extrapola a ≈ 1/4. Falta describir ese régimen y el caso de marginales distintas (las θ del paper).

## Teorema 3 (marginales idénticas con densidad $(1+\theta x)/2$: los tres regímenes) [D, N]

**Notación.** $F_\theta(x)=\tfrac{x+1}2+\tfrac\theta4(x^2-1)$ y $Q_\theta(u)=\bigl(-1+\sqrt{1-\theta(2-\theta-4u)}\bigr)/\theta$. Las patas son $(Q(U),Q(U),Q(1-U/2))$ más sus permutaciones, con $K$ uniforme como en el Teorema 2. Además $E|X|^3=\tfrac14$ para todo θ, porque el término impar se cancela. Por la simetría $X\mapsto-X$ se tiene $m_3(\theta)=-M_3(-\theta)$.

**(C) Si $\theta\ge-\tfrac13$, entonces $M_3=\tfrac14$ [D].** (Ya está en Blier-Wong y Chen, Ejemplo 1, ec. (24); ver el Corolario 4.)
- *Cota superior.* Por Hölder con exponentes $(3,3,3)$, $E[XYZ]\le E|X_1X_2X_3|\le\prod_i(E|X_i|^3)^{1/3}=\tfrac14$.
- *Se alcanza.* Se toman los módulos comonótonos, $|X_i|=W$, y en cada nivel $w$ los signos con paridad par. Por el Teorema 1, la paridad par es posible si y sólo si $q(w)=P(X<0\mid|X|=w)=\tfrac{1-\theta w}2\le\tfrac23$. Eso vale para todo $w\in[0,1]$ si y sólo si $\theta\ge-\tfrac13$.
- *Uniformes.* Con $\theta=0$ es el caso simétrico. La cota $E|X|^3$ con marginales simétricas está en Bernard, Chen, Rüschendorf y Vanduffel, *Coskewness under dependence uncertainty* (arXiv:2303.17266), Teorema 3.1 y Corolario 3.1.

**(B) [D] Si $-\tfrac23\le\theta\le-\tfrac13$, entonces $M_3=\tfrac32\int_0^{s}Q(u)^2Q(1-u/2)\,du+\tfrac{\beta^4}4$, con $\beta=\tfrac2{3|\theta|}-1$ y $s=F(-\beta)$ [D, N].**
- *Plan.* Patas para $u\in[0,s]$. El resto es el bloque simétrico $[-\beta,\beta]$. En él los módulos son comonótonos y la paridad es par nivel a nivel, posible porque $q(w)\le\tfrac{1+|\theta|\beta}2\le\tfrac23$. El bloque aporta $\int_{-\beta}^\beta|x|^3f=\beta^4/4$.
- *De dónde sale β.* Es la raíz $\ne1$ de $3\theta r^2+2r-(2+3\theta)=0$, que equivale a $2F(r)+F(-r)=2$. Es la condición para que la pata termine en $(-\beta,-\beta,\beta)$.
- *Dual.* $\varphi'=x\,b(x)$ en $[-1,-\beta]$, $x|x|$ en $[-\beta,\beta]$ y $a(x)^2$ en $[\beta,1]$. Es continua, porque $b(-\beta)=\beta$ y $a(\beta)=-\beta$.
- *Borde del cubo.* Como en el Teorema 2, paso 1: $\varphi'(\pm1)=\pm1$ también acá, así que un mínimo en el borde sólo puede estar en las esquinas pares, $(1,1,1)$ o permutaciones de $(-1,-1,1)$ (extremos de patas, $g=0$). Lo mismo vale en (A).
- *Clasificación de puntos críticos, como en el Teorema 2, todo cualitativo.*
  - $\psi=x\varphi'\ge0$ es decreciente en $[-1,0]$ y creciente en $[0,1]$. Por lo tanto $P=xyz\ge0$.
  - Para cada $P>0$ hay un único $l<0$ y un único $r>0$. Los tipos posibles son $(l,l,r)$, que dan las patas o los puntos $(-w,-w,w)$ del bloque, y $(r,r,r)$, que da $(w,w,w)$ del bloque o, en el tramo $R$, $a(r)=-r$. Esto último lleva a la misma cuadrática, con raíces $1$ y $\beta$.
  - Se descartan $(l,r,r)$ y $(l,l,l)$.
  - Con $P=0$ sólo queda el $(0,0,0)$.
- *El punto $(1,1,1)$, sin cuentas.* Sobre la diagonal, $\tfrac{d}{dt}g(t,t,t)=3(\varphi'(t)-t^2)=3(a(t)^2-t^2)$ para $t\in[\beta,1]$. Como $a<0$, el signo es el de $-(a(t)+t)$. Además $a(t)+t<0\iff F(-t)>2-2F(t)\iff 3\theta t^2+2t-(2+3\theta)>0$, que vale estrictamente entre las raíces $\beta$ y $1$ porque $\theta<0$. Entonces $g(1,1,1)>g(\beta,\beta,\beta)=0$.
- **Por lo tanto, (B) no usa nada numérico: es [D].** Las comparaciones con el LP de abajo son sólo un control.

**(A) Si $-1\le\theta<-\tfrac23$, vale la forma del Teorema 2 [D, N].** Son las patas hasta $s^*(\theta)$, más el bloque negativo log-mezclable con producto $-\kappa$, donde $E_\theta(s^*)=0$.
- *Uniformidad en θ.* `exp07_uniforme_theta.py` certifica por intervalos, en cajas de θ:
  - el corchete de $s^*$ con $\beta<0$;
  - los signos de $\varphi''$ y $\psi_L'$ en $[x_0,\alpha]$ y de $\psi_R'$ en $[\beta,0]$.
- *Lo que es cualitativo para todo θ.* Ya no son lemas numéricos:
  - $(l,l,l)$ es imposible, porque $b(l)\ge\beta>\alpha\ge l$;
  - $(r,r,r)$ lleva a la cuadrática $3\theta r^2+2r-(2+3\theta)=0$, cuya otra raíz es negativa con $\theta<-\tfrac23$ y no sirve porque $a<0$;
  - $x_0=Q(1+\theta/2)$ y $a(0)=x_0$;
  - la densidad de $\log|X|$ en el bloque es creciente para $\theta<0$, y la condición de media de Wang–Wang (Cor. 2.9) vale con igualdad, $\mu=b-\tfrac{b-a}3$, justamente porque $E_\theta(s^*)=0$. (El bloque negativo de producto constante es también el caso de igualdad de la Prop. 3.2 de Bernard, Chen, Rüschendorf y Vanduffel, arXiv:2303.17266.)
  - $g(1,1,1)>0$ sale del mismo argumento de la diagonal. Se parte del punto $(c',c',c')\in S$ con $c'=-\kappa^{1/3}\in[\alpha,\beta]$, donde $g=0$:
    - en $[c',\beta]$, $\tfrac{d}{dt}g(t,t,t)=-3(\kappa+t^3)/t>0$;
    - en $[\beta,0]$, $|a|\ge|\alpha|>|t|$;
    - en $(0,1)$, $a(t)+t<0$ por la misma cuadrática.

    Este argumento también reemplaza la suma inferior (c) de `exp05` en el Teorema 2.
- *Hasta dónde llega.* El bloque negativo existe sólo si $1+\theta/2<s<\tfrac23$, es decir, si $\theta<\theta_0=-\tfrac23$. `exp07` certifica por intervalos $[-1,\theta_c]$ con $\theta_c=-0{,}66687$ (corrección de la revisión 2: la corrida llega a $-0{,}6668652$, no a $-0{,}66686$). El tramo $[-0{,}67,-\tfrac23)$ se cierra con el lema siguiente, así que **no queda franja [N]**.
- **Lema de la franja [D, N].** Sea $\lambda=\alpha/\beta$ (con $\alpha<\beta<0$).
  1. *Los signos se siguen de $\lambda>4(1+|\beta|)$*, para cualquier $\theta\in[-1,0)$:
     - En $[x_0,\alpha]$ vale $b\in[\beta,0]$, $|x|\ge|\alpha|$ y $|b'|=f(x)/(2f(b))\ge1/(2(1+|\beta|))$, porque $f(x)\ge\tfrac12$ para $x<0$. Entonces $b+xb'\ge-|\beta|+|\alpha|/(2(1+|\beta|))>0$ y $2xb+x^2b'\le|x|\bigl(2|\beta|-|\alpha|/(2(1+|\beta|))\bigr)<0$.
     - En $[\beta,0]$ vale $a\le\alpha<0$, $|x|\le|\beta|$ y $|a'|=2f(x)/f(a)\le2(1+|\beta|)$. Entonces $a+2xa'\le-|\alpha|+4(1+|\beta|)|\beta|<0$, y $\psi_R'=a(a+2xa')>0$.
  2. *Raíz con $\lambda>5$.* Sea $W=|X|/|\beta|\in[1,\lambda]$ en el bloque. Su densidad es $\propto1+cw$ con $c=|\theta||\beta|$, y $E=3E[\log W]-2\log\lambda$. Frente a la uniforme, $E[\log W]-E_u[\log W]=c\,\mathrm{Cov}_u(\log W,W)/E_u(1+cW)\le c(\lambda-1)\log\lambda/4$. Entonces $E\le E_0(\lambda)+3|\alpha|(\lambda-1)\log\lambda/(4\lambda)$, con $E_0(\lambda)=3\frac{\lambda\log\lambda-\lambda+1}{\lambda-1}-2\log\lambda$, y además $E\ge E_0(\lambda)$, porque $\mathrm{Cov}_u(\log W,W)\ge0$ (las dos funciones crecen). Como $E_0(\lambda)\sim\log\lambda-3$, eso da directamente $E\to+\infty$ cuando $\beta\to0^-$.
     - $\lambda(s)=|\alpha|/|\beta|$ es **estrictamente decreciente** en $s$, porque $\alpha=Q(s)$ crece y $|\beta|=|Q(1-s/2)|$ crece; recorre $(1,\infty)$. Entonces hay un único $s_5$ con $\lambda(s_5)=5$, y $\lambda>5$ en todo el tramo entre el extremo del bloque y $s_5$, que es donde queda la raíz. En $s_5$, $E\le E_0(5)+0{,}966\,|x_0(\theta)|$, ya que $|\alpha|<|x_0|$.
     - Se tiene $E_0(5)=-0{,}1835$, y $|x_0(\theta)|\le0{,}005$ en $[-0{,}67,-\tfrac23)$.
     - Por lo tanto $E<0$ ahí, y hay una raíz $s^*$ con $\lambda>5>4(1+|\beta|)$.
     - Verificación por intervalos en `exp11_franja.py` (salida en `exp11_salida.txt`): la cota es $\le-0{,}1787$ en todo el tramo.
  3. Cuando $\theta\to-\tfrac23$, el cociente $\lambda$ tiende a $\approx8{,}5774$, la raíz de $E_0$ (límite de densidad uniforme). Coincide con el $\alpha/\beta\approx8{,}577$ que reporta la revisión.

**Continuidad entre regímenes.**
- En $\theta=-\tfrac23$, (A) y (B) dan el mismo plan: las tres patas puras, con unión en $c=0$.
- En $\theta=-\tfrac13$, (B) da $s=0$ y $\beta=1$, que es el plan de (C).

**Comparación con el LP [N].**

| θ | régimen | valor | LP extrapolado |
|---|---|---|---|
| −0,9 | A | 0,204135 | 0,20412 |
| −0,5 | B | 0,2490618 | 0,24907 |
| −0,3 | C | 0,25 | 0,25001 |
| 0 | C | 0,25 | 0,24978 ($n=48$) |

El chequeo numérico del dual en B (θ = −0,4, −0,5, −0,6) da gaps $\ge-4\cdot10^{-9}$, que es error de interpolación.

**Por simetría**, $m_3(\theta)=-\tfrac14$ si $\theta\le\tfrac13$, y para $\theta\ge\tfrac23$ (respectivamente $\in[\tfrac13,\tfrac23]$) $m_3$ es menos el valor de A (respectivamente B) en $-\theta$.

## Corolario 4 (cuándo $M_3=\tfrac14$, marginales lineales distintas) [D]
**Crédito.** Este corolario y el régimen (C) del Teorema 3 están esencialmente en Blier-Wong y Chen (arXiv:2604.22667), Teorema 1 y Ejemplo 1: su ec. (24) es la condición de dos lados. Acá se reescriben con la notación del Teorema 1 de este proyecto y se agrega la prueba por niveles. **Lo nuevo de este proyecto es el Teorema 2, el régimen (A) con $\theta\ne-1$ y el régimen (B).**

**Enunciado.** Sean $X_i$ con densidades $(1+\theta_ix)/2$ en $[-1,1]$, $|\theta_i|\le1$. Entonces $M_3\le\tfrac14$ siempre, y
$$M_3=\tfrac14\iff \theta_1+\theta_2+\theta_3\ge-1\ \text{ y }\ \theta_j+\theta_k-\theta_i\le1\ \text{ para todo } i\text{ (con }\{i,j,k\}=\{1,2,3\}).$$
Por simetría ($X\mapsto-X$), $m_3=-\tfrac14$ si y sólo si $\theta_1+\theta_2+\theta_3\le1$ y $\theta_i-\theta_j-\theta_k\le1$ para todo $i$.

*Prueba.*
1. **Los módulos son uniformes.** $|X_i|$ tiene densidad $f_i(w)+f_i(-w)=1$ en $[0,1]$, cualquiera sea $\theta_i$. Por Hölder con exponentes $(3,3,3)$, $E[X_1X_2X_3]\le E[W_1W_2W_3]\le\prod_i(EW_i^3)^{1/3}=\tfrac14$.
2. **Cuándo hay igualdad.** El supremo se alcanza: el conjunto de acoplamientos con marginales dadas es compacto (débilmente) y $xyz$ es continua y acotada en $[-1,1]^3$. La igualdad en Hölder exige que los $W_i^3$ sean proporcionales. Como tienen la misma ley, $W_1=W_2=W_3=W$ casi seguro. Además hace falta $X_1X_2X_3\ge0$ casi seguro, es decir, paridad par de los signos.
3. **Reducción al Teorema 1.** Dado $|X_i|=w$, el signo de $X_i$ es negativo con probabilidad $q_i(w)=f_i(-w)=(1-\theta_iw)/2$, y eso lo fija la marginal. Por lo tanto $M_3=\tfrac14$ si y sólo si, para casi todo $w$ (y, como las condiciones $1-g_{q(w)}(S)\le0$ son continuas en $w$, para todo $w\in[0,1]$), existe una ley de signos con marginales $q(w)$ y paridad par. Por el Teorema 1 eso ocurre si y sólo si $1-g_{q(w)}(S)\le0$ para todo $|S|$ impar. La ley del Teorema 1 se puede elegir medible en $q$, así que el acoplamiento nivel a nivel está bien definido.
4. **Basta mirar $w=1$.** $g_{q(w)}(S)$ es afín en $w$. En $w=0$ vale $\tfrac32\ge1$ para todo $|S|$ impar, así que la condición vale en $[0,1]$ si y sólo si vale en $w=1$, donde $q_i=(1-\theta_i)/2$:
   - $S=\{1,2,3\}$: $\sum_i(1+\theta_i)/2\ge1$, o sea $\sum\theta_i\ge-1$;
   - $S=\{i\}$: $(1+\theta_i)/2+\sum_{j\ne i}(1-\theta_j)/2\ge1$, o sea $\theta_j+\theta_k-\theta_i\le1$. $\square$

**Casos particulares.**
- Con $\theta_i=\theta$ se recupera el régimen (C) del Teorema 3, $\theta\ge-\tfrac13$.
- Los dos ejemplos del paper caen fuera de la condición, por eso sus valores son $<\tfrac14$:
  - $(0{,}99;-0{,}99;0)$: $\theta_1+\theta_3-\theta_2=1{,}98>1$;
  - $(-0{,}99;-0{,}98;-0{,}97)$: $\sum\theta=-2{,}94<-1$.
- **Control por LP** (`exp08_cuarto.py`, salida en `exp08_salida.txt`, extrapolación $C/n^2$):

| θ | ¿cumple la condición? | LP extrapolado |
|---|---|---|
| (0,4; 0,3; −0,2) | sí | 0,25002 |
| (−0,3; −0,3; −0,3) | sí | 0,25000 |
| (0,6; 0,5; 0) | no, por poco | 0,25002 |
| (−0,5; −0,4; −0,2) | no, por poco | 0,25000 |
| (0,99; −0,99; 0) | no | 0,23984 |
| (−0,99; −0,98; −0,97) | no | 0,18456 |

  Los dos casos que fallan "por poco" no se distinguen de $\tfrac14$ con este LP: el déficit es chico cuando la violación es chica. Con θ idénticas, el régimen (B) lo cuantifica: con θ = −0,4 (suma −1,2) el déficit es $2{,}3\cdot10^{-5}$. No contradicen el corolario, pero tampoco lo confirman: el corolario es [D] por la prueba, no por el LP.

## Teorema 5 (marginales lineales distintas fuera de la región 1/4: dos estructuras) [5.1: D, N; 5.2: D, N]
Las dos estructuras usan el mismo esquema de certificado: $\varphi_i'(x)=P(x)/x$, donde $P(x)$ es el nivel del punto $x$ en el plan; $\psi_i=x\varphi_i'$ tiene a $P$ como valor común. Las condiciones de cada estructura (monotonía de los caminos, masas no negativas) se verifican numéricamente en cada ejemplo. Por eso los valores son [N] aunque el esquema de la prueba sea el de los Teoremas 2 y 3.

### 5.1 Patas generales más bloque log-mezclable (tipo A), ej. θ = (−0,99; −0,98; −0,97)
- **Estructura.** Un parámetro $\rho$ baja de $1$ a $\rho_T\in(-1,0)$.
  - Cada coordenada tiene un punto bajo $l_i(\rho)<0$ y uno alto $r_i=-\rho\,l_i$. Las tres razones alto/bajo son iguales porque el producto $P$ tiene que ser común a las tres patas.
  - Las $l_i$ resuelven $F_i(l_i)+F_j(-\rho l_j)+F_k(-\rho l_k)=2$.
  - La pata de tipo $i$ es $(r_i$ en la coordenada $i$, $l$ en las otras$)$, con masa acumulada $M_i=1-F_i(r_i)$, y $P=-\rho\,l_1l_2l_3$.
  - Al final hay un bloque $X_i\in[l_i(\rho_T),r_i(\rho_T)]$, todo negativo, con $\sum\log|X_i|=\log\kappa$ y $\kappa=-P(\rho_T)$. Su masa es la misma en las tres coordenadas, $1-\sum M_i$, automáticamente.
- **Mezclabilidad del bloque.** Los rangos de $\log|X_i|$ tienen todos largo $\ell=-\log|\rho_T|$, y las densidades de $\log|X_i|$ en el bloque son crecientes ($\theta_i<0$). Wang y Wang (2016, *Math. Oper. Res.* 41, 808–826, \"Joint mixability\"), Teorema 3.2: densidades decrecientes en soportes acotados son conjuntamente mezclables si se cumple la desigualdad de medias (2.2), $\sum a_i+\max_i\ell_i\le\sum\mu_i\le\sum b_i-\max_i\ell_i$. El comentario que sigue al teorema extiende el resultado a densidades crecientes (por $X\mapsto-X$). La necesidad es su Teorema 2.1(a). Numeración cotejada con el preprint de julio de 2015 (math.uwaterloo.ca/~wang). Acá el lado derecho vale con igualdad por la definición de $\rho_T$. El lado izquierdo vale porque, con densidades crecientes, $\mu_i\ge(a_i+b_i)/2$, así que $\sum\mu_i\ge\sum a_i+\tfrac32\ell\ge\sum a_i+\ell$.
- **Puntos críticos de $g$**, con $\varphi_i'(\pm1)=\pm1$ (en $\rho=1$, $P=1$):
  - $(l,l,r)$ son las patas;
  - $(l,l,l)$ exige $\rho=-1$;
  - $(l,r,r)$ exige $\rho^2=-\rho$, o sea $\rho\in\{0,-1\}$; $(r,r,r)$ exige $\rho^3=\rho$, y $\rho=1$ es la esquina $(1,1,1)$;
  - el nivel $p=0$ ($\rho=0$) va aparte, porque en una coordenada nula la ecuación $\psi_i=p$ no dice nada: hay que usar $\varphi_i'(0)=l_j(0)l_k(0)=x_jx_k$. Eso fuerza exactamente un cero y las otras dos coordenadas en $l$, que es el punto de pata $(0,l_j,l_k)$. En particular $(l,r,r)$ y $(r,r,r)$ con $\rho=0$, es decir $(l_i,0,0)$ y $(0,0,0)$, no son críticos, porque $\varphi_j'(0)=l_il_k\ne0$. (Corrección de la revisión 3, T.3; la conclusión no cambia.)
  - $P=-\kappa$ es la superficie del bloque.

  Basta entonces con: $P$ estrictamente monótono; $l_i$ estrictamente crecientes y $M_i$ estrictamente crecientes, que dan $\psi_i$ monótona en cada tramo; $\rho_T>-1$; y $g(1,1,1)>0$.
- **Ejemplo del paper.** `exp09_patas_generales.py`, salida en `exp09_salida_ej2.txt`:
  - $\rho_T=-0{,}14910$, $\kappa=0{,}0049471$, masa del bloque $0{,}16145$;
  - todas las monotonías valen en la grilla;
  - $g(1,1,1)=1{,}084$ (revisión 3: $I_i=0{,}5420947$ en las tres coordenadas, $g(1,1,1)=1{,}084189$; `exp09` da $I_i\approx0{,}54206$ por interpolación);
  - $\min g\approx-8\cdot10^{-7}$, que es error de interpolación;
  - valor primal $\approx0{,}184534$, dual $\approx0{,}184542$, LP extrapolado $0{,}18456$. El dual de `exp09` tiene un error de interpolación de $\approx9\cdot10^{-6}$: con cuadratura fina (revisión 3, Newton en dps 30) primal y dual coinciden en 14 dígitos, $0{,}18453348324721$.
  
  **$M_3=0{,}1845335\ldots$** (redondeado, $0{,}18453$). El BRA del paper da ≈ 0,18.
- **Certificado por intervalos (`exp12_krawczyk_ej2.py`, salida en `exp12_salida.txt`) → [D, N].** En 577 cajas de $\rho$ que cubren $[-0{,}1511,\,1]$:
  - Krawczyk con forma centrada en $\rho$: existe una única solución $l(\rho)$ en cada caja;
  - pegado: en cada $\rho$ compartido por dos cajas consecutivas, Krawczyk en la envolvente de las dos cajas $L$ da solución única (576/576 uniones). Por lo tanto las soluciones de cajas vecinas coinciden y el camino es continuo (laguna señalada en la revisión 3, T.5);
  - por la función implícita (Cramer por intervalos): $dl_i/d\rho<0$, $dr_i/d\rho>0$ y $dP/d\rho>0$, que son todas las monotonías que usa la clasificación;
  - $E(-0{,}148101)>0>E(-0{,}150101)$, así que $\rho_T\in[-0{,}1501,-0{,}1481]\subset(-1,0)$;
  - $g(1,1,1)=I_1+I_2\ge1{,}0413$, sumando por cajas los tramos con $\rho\in[0,1]$, incluida la parte $\rho\in[0,\rho_b]$ de la caja que cruza $0$ (antes quedaba afuera; revisión 3, T.4), y descartando los tramos donde $\varphi_i'>0$. El valor preciso es $1{,}084189$.

  Con esto, $M_3$ para este ejemplo es **el valor de la estructura 5.1 [D, N]**. El número $0{,}1845335$ es numérico (cuadratura); la estructura y la optimalidad están certificadas.

### 5.2 Régimen de paridad con módulos desiguales, ej. θ = (0,99; −0,99; 0)
- **Estructura.** Tres patrones de signo pares, $(+,-,-)$, $(-,-,+)$ y $(+,+,+)$, con masas acumuladas $A$, $B$, $C$ desde los extremos.
  - Los módulos se leen de las colas: $n_1=Q_1(B)$, $p_1=Q_1(1-A-C)$, $n_2=Q_2(A+B)$, $p_2=Q_2(1-C)$, $n_3=Q_3(A)$, $p_3=Q_3(1-B-C)$.
  - El producto es común: $p_1|n_2||n_3|=|n_1||n_2|p_3=p_1p_2p_3=P$. Son dos ecuaciones para dos incógnitas en cada $s=A+B+C$.
  - Por la simetría $(x_1,x_2,x_3)\mapsto(-x_2,-x_1,x_3)$ se tiene $B=C$.
- **Puntos críticos de $g$.** Ahora $\psi_i\ge0$, así que sólo hay críticos con paridad par.
  - El cuarto patrón $(-,+,-)$ tiene producto $(|n_1|/p_1)^2P$, que es igual a $P$ sólo si $|n_1|=p_1$. Numéricamente $|n_1|/p_1\in[0{,}573;\,0{,}9995]$ para $s<0{,}99$; **ojo:** vuelve a valer $1$ en $s_c=98/99$, donde el camino se corta (ver la corrección abajo). En la esquina $(-1,1,-1)$, $g=0{,}43>0$.
- **Valor.** `exp10_paridad_desigual.py`, salida en `exp10_salida_ej1.txt`:
  - primal $0{,}2398548$, dual $0{,}2398550$, LP extrapolado $0{,}23984$;
  - $\min g\ge-1{,}2\cdot10^{-6}$ en la grilla, que es error de interpolación, y $>0$ en búsqueda local.

  **$M_3\approx0{,}239855$ [N].** El BRA del paper da ≈ 0,24. (Valor preciso más abajo: $0{,}2398547335$.)
- **Corrección (2026-12-02): el camino no termina en $P=0$ sino en un cruce, y después hay un bloque como en el régimen (B).** Por la simetría, $B=C$, $n_2=-p_1$ y $p_2=-n_1$, y el camino principal es **una** ecuación en $(A,B)$, $p_1|n_3|=|n_1|p_3$, o sea
  $$h(A,B)=Q_1(1-A-B)\,(1-2A)+Q_1(B)\,(1-4B)=0,\qquad 0\le B\le B_c .$$
  - La versión anterior (`exp13_cola_paridad.py`) seguía el camino hasta $p_1=0$ y dejaba una "cola" conjetural. Eso estaba mal: antes de llegar ahí, $|n_1|/p_1$ alcanza $1$ y a partir de ese punto el cuarto patrón $(-,+,-)$ tendría producto $(|n_1|/p_1)^2P>P$, así que el dual de ese camino no es factible. El rango "$|n_1|/p_1\le0{,}9995$ para $s<0{,}99$" de arriba era correcto pero cortaba justo antes del cruce, que está en $s_c=98/99$.
  - **El cruce es exacto en racionales:** $B_c=\tfrac{49}{198}$, $A_c=\tfrac{49}{99}$, y ahí $|n_1|=p_1=|n_2|=p_2=|n_3|=p_3=\beta=\tfrac1{99}$. Se verifica con `Fraction`: $F_1(-\tfrac1{99})=\tfrac{49}{198}$, $F_1(\tfrac1{99})=1-A_c-B_c$, $n_3=2A_c-1=-\tfrac1{99}$ y $p_3=1-4B_c=\tfrac1{99}$. De dónde sale: en el cruce todos los módulos valen $\beta$, así que $n_3=-\beta$ y $p_3=\beta$. Con $B=F_1(-\beta)$, la condición $p_3=1-4B=\beta$ es $\theta_1\beta^2-\beta+1-\theta_1=(\beta-1)(\theta_1\beta+\theta_1-1)=0$, de donde $\beta=(1-\theta_1)/\theta_1=\tfrac1{99}$. Las masas cierran solas, porque $F_1(\beta)-F_1(-\beta)=\beta$ (el término en $\theta$ se cancela).
  - **Bloque.** El resto es el cubo $[-\beta,\beta]^3$, de masa $\beta=\tfrac1{99}$ en cada coordenada. Reescalado a $[-1,1]$, las densidades condicionales son $(1+\theta_i\beta u)/2$, con $\theta'=(0{,}01;\,-0{,}01;\,0)$. Esas cumplen el Corolario 4 con mucho margen, así que en el bloque se toman módulos comonótonos con paridad par nivel a nivel, y el bloque aporta $\beta\cdot\beta^3\cdot\tfrac14=\beta^4/4$. Es la misma forma que el régimen (B) del Teorema 3.
  - **Valor:** $M_3=\int_0^{s_c}P\,ds+\beta^4/4=0{,}2398547335$ (cuadratura en dps 30 sobre la elipse del Teorema 6; mi trapecio anterior daba $0{,}23985476$; coincide con el primal y el dual de `exp10` a $10^{-7}$). Control: el resto desde $B_0=0{,}235$ vale $1{,}51991\cdot10^{-6}$ con la estructura nueva, contra $1{,}5197\cdot10^{-6}$ de la estructura vieja y $1{,}5177\cdot10^{-6}$ del LP fino (cota inferior discretizada). El orden es el esperado.
- **Dual.** $\varphi_i'(x)=P(x)/x$ en los tramos de patas ($|x|\ge\beta$) y $\varphi_i'(x)=x|x|$ en $[-\beta,\beta]$. Es continua en $\pm\beta$ porque en el cruce $P=\beta^3$. En el bloque, $g=\sum|x_i|^3/3-x_1x_2x_3\ge0$ por AM-GM, con igualdad exactamente en los puntos de módulos iguales y paridad par, que es el soporte del bloque. Las constantes se fijan con $g=0$ en el soporte: las tres patas se pegan al bloque, así que alcanza una sola condición.
- **Optimalidad, todo cualitativo salvo los hechos certificados abajo.**
  - $\psi_i=x\varphi_i'\ge0$ es decreciente en $[-1,0]$ y creciente en $[0,1]$. En las patas eso sale de que $n_1,n_3$ crecen, $p_1,p_3$ decrecen y $P=p_1|n_1|p_3$ decrece (con $n_2=-p_1$, $p_2=-n_1$). En el bloque, $\psi=|x|^3$.
  - Por lo tanto, para cada nivel $P>0$ hay un único $l_i<0$ y un único $r_i>0$, y los críticos interiores tienen paridad par. Con $P\le\beta^3$ son los puntos del bloque. Con $P>\beta^3$, los patrones $(+,-,-)$, $(-,-,+)$ y $(+,+,+)$ son las patas, y $(-,+,-)$ tiene producto $(|n_1|/p_1)^2P\ne P$ porque $|n_1|<p_1$ en $(0,B_c)$. Con $P=0$ sólo queda el origen, que está en el bloque.
  - Borde: $\varphi_i'(\pm1)=\pm1$, así que, por KKT como en el Teorema 2, sólo pueden ser mínimos de borde las esquinas pares. Tres son comienzos de patas ($g=0$), y la cuarta es $(-1,1,-1)$, donde $g=-2\int_{-1}^1\varphi_1'=0{,}430>0$.
  - $g$ es $C^1$ ($\varphi_i'$ continua), así que $\min g=0$ y el plan es óptimo.
- **Certificado por intervalos (`exp14_krawczyk_ej1.py`, salida en `exp14_salida.txt`) → [D, N].**
  - (e) el cruce exacto, en racionales;
  - (a, b) Newton por intervalos para $A(B)$ en 128 cajas que cubren $[0,\tfrac{49}{198}]$, con $h_A<0$ y $h_B\ge0{,}0318>0$ en cada caja, o sea $A'>0$, de donde salen todas las monotonías;
  - (c) $|n_1|-p_1<0$ por intervalos en $[10^{-3},B_c-10^{-3}]$, y en los dos tramos extremos (donde la diferencia se anula en los bordes) el signo de su derivada, en sub-cajas por bisección;
  - (d) $g(-1,1,-1)=2I_2$ con $I_2\ge0{,}0970$, una suma inferior por cajas, floja pero positiva (la cuadratura da $0{,}215$).

  Con esto, **$M_3$ para $\theta=(0{,}99;-0{,}99;0)$ es el valor de la estructura "patas más bloque de paridad" [D, N]**: $0{,}2398547335$ (numérico por cuadratura; estructura y optimalidad certificadas). El Teorema 6 lo vuelve a probar sin intervalos, para toda la familia.

**Qué falta:** nada en los dos ejemplos del paper: 5.1 y 5.2 están en [D, N]. Lo abierto es el mapa general de fases (cuál estructura vale para cada $(\theta_1,\theta_2,\theta_3)$), ver abajo.

### Mapa de fases (ver la sección 7 al final)
- La familia $\theta=(t,-t,0)$ quedó probada: es el Teorema 6.
- El mapa completo, con lo probado y lo conjeturado, está en la sección 7.

## Teorema 6 (la familia $\theta=(t,-t,0)$, todo $t$) [D]
**Enunciado.** Sean $X_1,X_2,X_3$ con densidades $(1+tx)/2$, $(1-tx)/2$ y $\tfrac12$ en $[-1,1]$. Entonces:
- si $|t|\le\tfrac12$, $M_3=\tfrac14$ (Corolario 4);
- si $\tfrac12<|t|\le1$, con $\beta=(1-|t|)/|t|\in[0,1)$,
$$M_3=\int_\beta^1 a\,\phi(a)\,p_3(a)\bigl[f_1(\phi(a))\,\phi'(a)+f_1(-a)\bigr]\,da+\frac{\beta^4}{4},$$
  donde $f_1(x)=(1+|t|x)/2$, $p_3(a)=2a-1+|t|(1-a^2)$ y $b=\phi(a)$ es la rama $b\ge0$ de la **elipse**
$$H(a,b)=|t|\,(2a^2-ab+b^2)-4a+2b+2-2|t|=0 .$$
  El óptimo es el plan de 5.2: tres patas de paridad hasta el cruce $a=b=\beta$ y, después, el bloque $[-\beta,\beta]^3$ del Corolario 4 reescalado (vacío si $|t|=1$).

Con $t<0$ se intercambian $X_1$ y $X_2$, así que alcanza con $t\in(\tfrac12,1]$. Valores (`exp15_familia_t.py`, salida en `exp15_salida.txt`): $M_3=0{,}2499752$ ($t=0{,}6$), $0{,}2489918$ ($0{,}75$), $0{,}2447431$ ($0{,}9$), $0{,}2398547$ ($0{,}99$), $0{,}2391874$ ($1$).

**Prueba. No usa nada numérico.** Coordenadas $a=|n_1|=p_2$ y $b=p_1=|n_2|$, con $B=C=F_1(-a)$ y $A=1-F_1(b)-F_1(-a)$. Entonces $p_3=1-4B=p_3(a)$ y $|n_3|=1-2A$.
1. **El camino es un arco de elipse.** La ecuación del camino $b(1-2A)=a\,p_3$ es, después de expandir, $\tfrac{a+b}2H(a,b)=0$ (comprobado con sympy). Como $a+b>0$, el camino es $H=0$. Sobre la diagonal, $H(a,a)=2(a-1)(ta+t-1)$, con raíces $a=1$ (el comienzo, $(1,1)$) y $a=\beta$ (el cruce).
2. **Es un gráfico creciente, con $b>a$ adentro.**
   - $H_b=2+t(2b-a)\ge2-ta>0$ si $b\ge0$. Por lo tanto, para cada $a$ hay a lo sumo una raíz $b\ge0$, y existe si y sólo si $H(a,0)=2ta^2-4a+2-2t\le0$. Esa cuadrática convexa vale $-2$ en $a=1$ y es $<0$ en $a=\beta$, porque $H(\beta,\beta)=0$ y $H$ crece en $b$. Entonces $\phi$ está definida y es suave en $[\beta,1]$.
   - $-H_a=4-4ta+tb>0$ en $[0,1]^2$, salvo en $(a,b)=(1,0)$ con $t=1$, que no está en el arco. Por lo tanto $\phi'=-H_a/H_b>0$, y $\phi$ crece de $\phi(\beta)=\beta$ a $\phi(1)=1$; en particular $b\in[\beta,1]$.
   - $\phi(a)\ne a$ en $(\beta,1)$, porque la diagonal sólo corta en $\beta$ y $1$. Además $\phi'(1)=(4-3t)/(t+2)<1\iff t>\tfrac12$, así que $\phi(a)>a$ en $(\beta,1)$. **Es acá donde entra $t>\tfrac12$.**
3. **Monotonías y masas.** Al recorrer el camino, $a$ baja de $1$ a $\beta$:
   - $B=F_1(-a)$ sube, así que $p_3$ baja;
   - $A$ sube, porque $-dA/da=f_1(b)\phi'-f_1(-a)$ tiene el signo de $D=f_1(b)(-H_a)-f_1(-a)H_b$, y
     $$2D=2-ta+3tb-2t^2ab+t^2(b^2-a^2)>0,$$
     ya que $2-2t^2ab\ge0$, $3tb-ta\ge2ta\ge0$ y $b\ge a$ (el único caso en que los dos primeros se anulan, $t=a=b=1$, da $2D=2$). Por lo tanto $|n_3|=1-2A$ baja.
   - $P=ab\,p_3$ baja estrictamente.

   Las masas de las tres patas son $dA$, $dB$ y $dC=dB$, todas $\ge0$. La masa que queda es $1-A-2B=\beta$ en el cruce, igual en las tres coordenadas, porque $F_1(\beta)-F_1(-\beta)=\beta$ y $X_3$ es uniforme.
4. **Bloque.** Reescalado a $[-1,1]$, las tres densidades condicionales tienen inclinaciones $\theta'=(t\beta,-t\beta,0)=(1-t,\,t-1,\,0)$. El Corolario 4 pide $\sum\theta'=0\ge-1$ y $\theta'_1+\theta'_3-\theta'_2=2(1-t)\le1$, que vale para $t\ge\tfrac12$. Entonces hay un acoplamiento con módulos comonótonos y paridad par, y el bloque aporta $\beta\cdot\beta^3/4$.
5. **Dual.** Es el de 5.2: $\varphi_i'=P/x$ en las patas y $x|x|$ en el bloque, continuo en $\pm\beta$ porque $P=\beta^3$ en el cruce.
   - $\psi_i\ge0$ es monótona a cada lado de $0$, por el paso 3.
   - Los críticos interiores con $P>\beta^3$ son las patas, salvo el cuarto patrón $(-,+,-)$, que tiene producto $(a/b)^2P<P$ por el paso 2. Con $P\le\beta^3$ son puntos del bloque, donde AM-GM da $g\ge0$. Con $P=0$ sólo queda el origen.
   - En el borde, $\varphi_i'(\pm1)=\pm1$ (en $a=b=1$, $P=1$), así que por KKT sólo quedan las esquinas pares. Tres son comienzos de patas, con $g=0$.
6. **La esquina $(-1,1,-1)$, sin cuentas.** Por la simetría, $\varphi_2(x)=\varphi_1(-x)+c$, así que $g(-1,1,-1)=-2\int_{-1}^1\varphi_1'$. El bloque no aporta, porque $x|x|$ es impar.
   - La parte negativa mide $N=\int_\beta^1\phi(y)\,p_3(y)\,dy$.
   - La parte positiva mide $\int_\beta^1\phi^{-1}(y)\,p_3(\phi^{-1}(y))\,dy$.
   - Como $\phi^{-1}(y)<y<\phi(y)$ y $y\mapsto y\,p_3(y)$ es creciente y positiva en $(\beta,1]$ (porque $p_3'(y)=2(1-ty)\ge0$ y $p_3(y)\ge p_3(\beta)=\beta$, con $p_3(y)=y(2-y)>0$ si $t=1$), el integrando positivo es $<y\,p_3(y)<\phi(y)\,p_3(y)$ punto a punto.

   Por lo tanto $\int\varphi_1'<0$ y $g(-1,1,-1)>0$.
7. $g$ es $C^1$ y $\min g=0$ en el soporte del plan, así que el plan es óptimo. Si $t=1$, entonces $\beta=0$ y el bloque se reduce al origen, con $\varphi_i'(x)=P/x\to0$. $\square$

**Valor.** La fórmula es una integral de una función algebraica. Además, la elipse tiene el punto racional $(1,1)$, así que se parametriza con la pendiente $m$ de la cuerda desde $(1,1)$:
$$a(m)=\frac{tm^2-2tm-2m-t+4}{t(m^2-m+2)},\qquad b(m)=\frac{2(-m^2-2tm+2m+t)}{t(m^2-m+2)},$$
con $m$ entre $1$ (el cruce, sobre la diagonal) y $(4-3t)/(t+2)$ (la tangente en $(1,1)$). El integrando queda racional en $m$, con denominador $t^4(m^2-m+2)^7$, así que **$M_3(t)$ es elemental** (racional más $\arctan$, con $\sqrt7$ del discriminante de $m^2-m+2$).
**Forma cerrada** (integración simbólica con sympy, y verificada contra la cuadratura en dps 30 en siete valores de $t$, con diferencia $<10^{-30}$, en `exp15` (5)). Para $\tfrac12\le t\le1$:
$$M_3(t)=\frac{(1-t)^4}{4t^4}+\frac{(2t-1)\,(287t^4-574t^3+4128t^2-3841t+1937)}{5145\,t^4}-\frac{4\sqrt7\,(t^2-t+1)(7t^2-7t+8)^2}{2401\,t^4}\arctan\frac{\sqrt7\,(2t-1)}{5}.$$
- En $t=\tfrac12$ da $\tfrac14$.
- En $t=1$ da $\dfrac{1937}{5145}-\dfrac{256\sqrt7}{2401}\arctan\dfrac{\sqrt7}5=0{,}2391873538\ldots$.
- Los dos arcotangentes que salen de la primitiva se combinan en uno solo. Con $x=(2m_0-1)/\sqrt7$ e $y=1/\sqrt7$ vale $1+xy=20/(7(t+2))>0$, así que $\arctan x-\arctan y=\arctan\frac{x-y}{1+xy}$, y $\frac{x-y}{1+xy}=-\sqrt7(2t-1)/5$ (revisión 5, R4: una sola versión, la de la resta).
- Rótulo: **[D]** (revisión 4). La primitiva $G(m)=Q(m)+C(t)\arctan\frac{2m-1}{\sqrt7}$ está guardada en `exp15b_primitiva.txt`; `exp15b_primitiva.py` comprueba simbólicamente $G'=R$ (identidad racional), evalúa exactamente $G(m_0)-G(1)+\beta^4/4$ y combina los arcotangentes con $\tan(x-y)=-\sqrt7(2t-1)/5$ y $1+xy=20/(7(t+2))>0$. Ya no depende de `integrate`. La concordancia a 30 dígitos queda como control.

**Controles [N]** (`exp15`):
- el LP multimarginal extrapolado da $0{,}249955$, $0{,}249000$ y $0{,}244734$ en $t=0{,}6$, $0{,}75$ y $0{,}9$, contra $0{,}249975$, $0{,}248992$ y $0{,}244743$;
- con $t=0{,}75$, el dual en una grilla $41^3$ da $\min g=-4{,}7\cdot10^{-7}$, que es error de interpolación, y $g(-1,1,-1)=0{,}122$.

**Qué cambia.** 5.2 era un ejemplo con certificado por intervalos. Ahora es un caso de una familia probada a mano, y el certificado de `exp14` queda como control independiente. El déficit $\tfrac14-M_3(t)$ es muy chico cerca de $t=\tfrac12$ ($1{,}1\cdot10^{-6}$ en $t=0{,}55$), lo que explica por qué el LP no distinguía los casos "por poco" del Corolario 4.

## 7. Mapa de fases para θ distintas [D en las fronteras, C en las estructuras]
**Reducción [D].** Cambiar el signo de dos coordenadas no cambia $X_1X_2X_3$ y cambia $(\theta_j,\theta_k)$ por $(-\theta_j,-\theta_k)$. Sea
$$\sigma(\theta)=\min_{\varepsilon}\ \varepsilon\cdot\theta,\qquad \varepsilon\in\{(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)\}.$$
- Las cuatro desigualdades del Corolario 4 son exactamente $\varepsilon\cdot\theta\ge-1$ para los cuatro $\varepsilon$. Por ejemplo, $\theta_j+\theta_k-\theta_i\le1$ es $(-\theta_j-\theta_k+\theta_i)\ge-1$, que es el caso $\varepsilon\cdot\theta$ con los signos de $j$ y $k$ cambiados.
- **A lo sumo una falla.** Si dos fallaran, sumándolas se tendría $2\theta_i<-2$ para algún $i$, lo cual es imposible. Por lo tanto, fuera de la región 1/4 hay un único $\varepsilon$ con $\varepsilon\cdot\theta<-1$, y después de cambiar dos signos se puede suponer $\varepsilon=(1,1,1)$, es decir $\sigma=\sum\theta_i<-1$, con las otras tres sumas $\ge-1$.
- Ejemplos: 5.2 y el Teorema 6, $(t,-t,0)$, pasan a $(-t,-t,0)$ cambiando los signos de $X_1$ y $X_3$, con $\sigma=-2t$. El Teorema 3 es $\sigma=3\theta$.

**Las tres fases**, en términos de σ solamente:

| fase | σ | estructura | estado |
|---|---|---|---|
| 1 | $\sigma\ge-1$ | un bloque, $M_3=\tfrac14$ | [D] (Corolario 4) |
| 2 | $-2\le\sigma<-1$ (ver la nota sobre σ = −2) | patas $(r_i,l_j,l_k)$ más bloque de paridad $[-\beta,\beta]^3$, con $\beta=\dfrac{2}{\lvert\sigma\rvert}-1$ | [D] para $-2<\sigma<-1$: Teorema 7 más el Lema C (§9). Antes ya estaba en θ idénticas (régimen B) y en $(-t,-t,0)$ (Teorema 6). σ = −2: ver la nota |
| 3 | $\sigma<-2$ | patas más bloque negativo log-mezclable | [D]: Teorema 9 (§10), con certificado por intervalos. Antes ya estaba en θ idénticas (régimen A) y en el ejemplo 5.1 |

**Nota sobre σ = −2 (revisión 4, O2).** Los Teoremas 7 y 9 piden σ > −2 y σ < −2. En σ = −2 el bloque es vacío (β = 0) y las patas llegan al origen. Está probado [D] en la familia $(-1,-1,0)$, que es el Teorema 6 con $t=1$. En general, $M_3$ es continuo en θ (las marginales varían débilmente y $x_1x_2x_3$ es continua y acotada), así que en σ = −2 es el límite de los valores de las fases 2 y 3; que la estructura sea la de patas hasta el origen es [C] fuera de $(-1,-1,0)$.

**Lo que está probado sobre las fronteras [D].**
1. **Frontera 1|2.** Es el Corolario 4.
2. **Frontera 2|3: el producto negativo es inevitable si $\sigma<-2$.** Con $\sigma=\sum\theta_i$ se tiene $P(X_i<0)=F_i(0)=\tfrac12-\tfrac{\theta_i}4$. Por Bonferroni, en **cualquier** acoplamiento,
   $$P(X_1,X_2,X_3<0)\ \ge\ \sum_iF_i(0)-2=\frac{-\sigma-2}{4}>0 .$$
   Por lo tanto, ningún plan, el óptimo incluido, tiene producto $\ge0$ casi seguro.
3. **Si $\sigma\ge-2$, hay planes con producto $\ge0$ casi seguro.** Por el Teorema 1 aplicado a los signos, con $q_i=F_i(0)$: la condición con $S=\{1,2,3\}$ es $\sum\theta_i\ge-2$, y la condición con $S=\{i\}$ es $\theta_j+\theta_k-\theta_i\le2$, que vale en el marco normalizado, donde $\theta_j+\theta_k-\theta_i\le1$ (fuera de ese marco puede fallar: θ = (−1, 1, 1); revisión 4, O1). Se acopla primero los signos con paridad par y después cada $X_i$ con su signo, por cuantiles condicionales.
   - Entonces σ = −2 es exactamente el umbral en que la paridad par global deja de ser posible. Es el análogo, a nivel de signos, de lo que el Corolario 4 hace a nivel de módulos ($w=1$).
4. **El β de la fase 2 sólo depende de σ.** El final del camino de patas en $l=(-\beta,-\beta,-\beta)$, $\rho=1$, exige $F_i(-\beta)+F_j(\beta)+F_k(\beta)=2$ para cada $i$. Pero
   $$F_i(-\beta)+F_j(\beta)+F_k(\beta)=\tfrac32+\tfrac\beta2-\tfrac{(1-\beta^2)\,\sigma}{4}\qquad(\text{con }\sigma=\textstyle\sum\theta_i)$$
   es simétrico en $i$: sólo entra $\sum\theta=\sigma$. La ecuación es $(1-\beta)\bigl(1+(1+\beta)\sigma/2\bigr)=0$, así que $\beta=2/|\sigma|-1$, que va de $1$ (en σ = −1, todo bloque) a $0$ (en σ = −2, bloque vacío). Los casos particulares son $\tfrac2{3|\theta|}-1$ (régimen B) y $(1-t)/t$ (Teorema 6).
   - Además, el bloque siempre admite el acoplamiento del Corolario 4. Las inclinaciones reescaladas son $\theta\beta$, con $\sum\theta_i\beta=\sigma\beta=|\sigma|-2\ge-1$ y las otras tres sumas $\ge-\beta\ge-1$.

**Evidencia para la fase 2 con θ asimétricas [N]** (`exp17_fase2.py`, salida en `exp17_salida.txt`). Se hace continuación del sistema de 5.1, $F_i(l_i)+\sum_{j\ne i}F_j(-\rho l_j)=2$, en $l_1\in[-1,-\beta]$. En los seis casos probados:
- θ = (−0,5; −0,5; −0,5), (−1; −0,6; −0,3), (−0,95; −0,95; 0), (−0,9; −0,9; −0,1), (−0,7; −0,5; −0,1) y (−1; −0,9; −0,05);
- el camino sale de $(-1,-1,-1)$ con $\rho=1$, baja hasta $\rho_{\min}\in[0{,}62;\,0{,}97]$ y **vuelve a $\rho=1$ exactamente en $l=(-\beta,-\beta,-\beta)$**, con la masa sobrante igual a β;
- $l_i$ crecen, $M_i$ crecen y $P$ baja;
- el valor de la estructura coincide con el LP extrapolado a $\le4\cdot10^{-5}$, por ejemplo $0{,}242679$ contra $0{,}24270$ con θ = (−1; −0,6; −0,3);
- el dual ($\varphi_i'=P/x$ en las patas, $x|x|$ en el bloque) da $\min g\ge-2\cdot10^{-6}$ en una grilla $41^3$, que es error de interpolación, con $g=0$ en las tres esquinas de las patas y $g(1,1,1)>0$.

  A diferencia de 5.1, ρ no es monótono, así que el certificado de `exp12` no se traslada tal cual: hay que parametrizar por $l_1$ (o por $P$).

**Evidencia para la fase 3 [N].** El LP de `exp16_fases.py` es demasiado grueso para ver la masa negativa: con $n=30$, la discretización por cuantiles redondea el exceso de Bonferroni, que es $(-\sigma-2)/4=0{,}025$ con θ = (−1; −1; −0,1). Pero el punto 2 la garantiza sin LP.

**Qué falta.**
- (i) Probar la fase 2 en general. **Hecho en buena parte: Teorema 7 (sección 8).** El esquema de la prueba del Teorema 6 debería extenderse, pero ya no hay elipse: el camino es una curva en $\mathbb R^3$.
- (ii) Probar que en la fase 3 vale siempre la estructura 5.1, con $\rho_T\in(-1,0)$. El punto 2 da la mitad necesaria: algo de producto negativo es inevitable.
- (iii) En la fase 2, ¿el óptimo tiene producto $\ge0$ casi seguro? Vale en todos los casos probados, y el punto 3 dice que es posible.

## 8. Teorema 7 (fase 2 con θ distintas) y Proposición 8 (fase 3, tramo positivo)
**Marco.** Después de cambiar dos signos, $\sigma=\sum\theta_i<-1$ y las otras tres sumas son $\ge-1$, con $|\theta_i|<1$ (el borde $|\theta_i|=1$ sale por continuidad de $M_3$ en las marginales). Sumando $\sigma<-1$ con $\theta_i+\theta_k-\theta_j\le1$ sale $\theta_i+\theta_k<0$ **para todo par**, así que a lo sumo una $\theta_i$ es positiva.

Las patas son $(r_i,l_j,l_k)$ con $l_i=-a_i$, $r_i=\rho a_i$ y masa acumulada $M_i=1-F_i(r_i)$. Se parametrizan por la masa total $S=\sum M_i$, con las ecuaciones $L_i+M_i=S$, donde $L_i=F_i(l_i)$ es la masa de $X_i$ por debajo de $l_i$. (Antes se llamaba $u_i$; se renombró porque $u_i$ queda para $D_i/\kappa$; revisión 4, O4.)

**Lema A (cantidad conservada) [D].** La masa que queda dentro de $[l_i,r_i]$ es la misma en las tres coordenadas (la de afuera es $S$, repartida en $M_i$ arriba y $L_i=M_j+M_k$ abajo; revisión 4, O3), y
$$K:=1-S=\tfrac{1+\rho}2\,a_i-\tfrac{\theta_i(1-\rho^2)}4\,a_i^2\qquad(i=1,2,3).$$
Con $\kappa=K/(1+\rho)$ y $D_i=(1+\rho)\theta_ia_i^2/4$ valen
$$\alpha_ia_i=\kappa-D_i,\qquad\gamma_ir_i=\rho(\kappa+D_i),$$
donde $\alpha_i=f_i(l_i)$ y $\gamma_i=f_i(r_i)$. Además, $u_i:=D_i/\kappa$ es función creciente de $\theta_i$ sola (a $\rho,\kappa$ fijos): ordenar las $u_i$ es ordenar las $\theta_i$. (sympy, `exp18` (1).)

**Lema B (tasas de masa) [D].** Derivando en $S$, con $x_i=1/(\gamma_ir_i)$, $y_i=1/(\alpha_ia_i)$ y $h_i=1/(x_i+y_i)$, el sistema lineal tiene solución única:
$$m_i:=M_i'=\frac{\mu+y_i}{x_i+y_i},\qquad\mu=\frac{\sum_ix_ih_i-2}{\sum_ih_i},\qquad a_i'=-\frac{1-m_i}{\alpha_i},\qquad(\log\rho)'=-\mu .$$
(Contra el sistema 4×4: error $2\cdot10^{-15}$, `exp18` (2).) Consecuencias, para $\rho\in(0,1]$:
- **$m_i<1$ siempre.** Equivale a $\sum_i(x_i-x_{\min})h_i<2$, que vale porque cada término es $<1$ y el del mínimo es $0$. Por lo tanto los $a_i$ decrecen.
- **$m_j>0$** equivale a $C_j:\ \sum_{i\ne j}f(u_i;u_j)>1$, con
  $$f(u;v)=\frac{(1-u)(1+\rho-v+\rho u)}{(1-v)(1+\rho-(1-\rho)u)}=1-\frac{\rho\,(u-v)(1+u)}{(1-v)(1+\rho-(1-\rho)u)}$$
  (la segunda forma es una cuenta directa, usando $Y_i=\kappa(1-u_i)$ y $X_i=\rho\kappa(1+u_i)$). En particular $f(u;v)\ge1$ si $u\le v$. Por lo tanto $C_j$ sólo puede fallar si $u_j$ es el **mínimo estricto**.
  - Si además $u_i\le0$, entonces $1-f(u_i;u_j)<\tfrac14$, porque $(u_i-u_j)/(1-u_j)<\tfrac12$ (ya que $u_j>-1$) y $\rho(1+u_i)/(1+\rho-(1-\rho)u_i)\le\rho/(1+\rho)\le\tfrac12$. (Numéricamente, $\min f\approx0{,}75$ en esa zona; `exp18` (3).)
- **$\mu>0$ al salir:** en $S=0$, $\sum_ix_ih_i=\sum_i(1-\theta_i)/2=\tfrac32-\tfrac\sigma2>2$ si y sólo si $\sigma<-1$. Así que ρ empieza bajando exactamente fuera de la región 1/4.
- $P$ decrece si $m_i\in(0,1)$, porque $r_i'=-m_i/\gamma_i<0$, $a_j',a_k'<0$ y $P=r_ia_ja_k$ es producto de tres factores positivos decrecientes. **No** se usa la monotonía de ρ, que es falsa: ρ vuelve a 1 (revisión 4, O5).

**Teorema 7 (fase 2) [D]; en general, junto con el Lema C (§9).** Sea $-2<\sigma<-1$ y supongamos que **todas las $\theta_i\le0$**, o que **dos $\theta_i$ son iguales**. Entonces
$$M_3=\int_0^{1-\beta}P\,dS+\frac{\beta^4}4,\qquad\beta=\frac2{|\sigma|}-1,$$
con el plan de patas $(r_i,l_j,l_k)$ y el bloque $[-\beta,\beta]^3$ de paridad. Para θ sin esas condiciones (una $\theta_i>0$ y las otras dos distintas) la misma conclusión vale siempre que se cumpla la condición $C$ ($m_j>0$) a lo largo del camino, y eso es el Lema C (§9, revisión 5): **el Teorema 7 vale para toda la fase 2**. (Antes de §9 sólo estaba verificado numéricamente en 80 casos al azar, `exp18` (4).)

*Prueba.*
1. **$C$ en las subfamilias.**
   - Todas $\le0$: todas las $u_i\le0$, así que si $u_j$ es el mínimo estricto, $\sum_{i\ne j}(1-f)<\tfrac12$.
   - Dos iguales, $\theta_i=\theta_k=\theta<0$ (por la observación de los pares). Si $\theta_j<\theta$, se aplica lo anterior. Si no, el mínimo no es estricto, o es el par: entonces $f(u_k;u_i)=1$ y $C_i$ vale.
2. **El camino existe y termina en el cruce.** La EDO del Lema B es suave mientras $a_i>0$ y $\rho\in(0,1]$ ($\alpha_i\ge(1-\theta_i)/2>0$ porque $a_i\le1$). Por el Lema B, $a_i$ decrece y ρ empieza bajando. La solución sólo puede salir del dominio así:
   - **$\rho\to0$, imposible:** con $\rho=0$ el Lema A da $K=\tfrac{a_i}2(1-\tfrac{\theta_ia_i}2)>0$, pero $\sum M_i=\tfrac32+\tfrac\sigma4$ da $K=-\tfrac12-\tfrac\sigma4<0$ cuando $\sigma>-2$.
   - **$a_i\to0$, imposible:** por el Lema A, $K\to0$ y todos los $a_j\to0$; entonces $\sum M_i\to\tfrac32+\tfrac\sigma4\ne1$.
   - **$\rho\to1$:** el Lema A con $\rho=1$ da $a_i=K$ para los tres $i$, y $\sum M_i=1-K$ es la ecuación final de §7, punto 4, con raíces $K\in\{1,\beta\}$. Como $S>0$, $K=\beta$: **es el cruce**, con masa restante β.

   Detalle del argumento global (revisión 4):
   - (i) $K=(1+\rho)\kappa>0$ en todo el camino, porque $\kappa=\tfrac{a_i}2(1-\tfrac{\theta_iwa_i}2)>0$; por lo tanto $S<1$.
   - (ii) Si la solución existe en $[0,S^*)$, los límites cuando $S\to S^*$ existen: los $a_i$ son monótonos y acotados, y ρ queda determinado por los $a_i$ y $K=1-S$ a través del Lema A.
   - (iii) En cualquier punto con $a_i>0$ y $\rho\in(0,1]$, el sistema lineal del Lema B es invertible, porque $\sum_ih_i>0$ (todos los $x_i,y_i>0$). Por la función implícita, un límite interior se prolonga.

   Juntando (i)–(iii) con los tres casos de salida, el camino llega al cruce. Toda la conservación de masa vale por construcción, y $m_i\in(0,1)$ da todas las monotonías.
3. **Dual.** $\varphi_i'=P/x$ en las patas y $x|x|$ en el bloque.
   - Es continua, porque en el cruce $P=\beta^3$.
   - $\psi_i$ es monótona a cada lado.
   - Críticos con $P>\beta^3$: los patrones $(r,l,l)$ son las patas; $(r,r,r)$ tiene producto $\rho^2P<P$ porque $\rho<1$ adentro; los impares tienen producto negativo. Con $P\le\beta^3$, el bloque, donde vale AM-GM y el Corolario 4 reescalado (§7, punto 4). Con $P=0$, el origen.
   - Borde: KKT con $\varphi_i'(\pm1)=\pm1$.
4. **La esquina $(1,1,1)$, sin cuentas.** $I_i:=\int_{-1}^1\varphi_i'=-\int\prod_ja_j\,d\rho$, igual para los tres $i$. Integrando por partes, con $\Pi=\prod a_j$ decreciente de $1$ a $\beta^3$ y $\rho\le1$,
   $$I=(1-\beta^3)+\int\rho\,d\Pi>(1-\beta^3)+\int d\Pi=0,$$
   así que $g(1,1,1)=g(1,-1,-1)+I_2+I_3=2I>0$. $\square$

*Controles [N]* (`exp18` (4)): 300 θ al azar en la fase 2 (120 con todas ≤ 0, 100 con dos iguales, 80 con una positiva). Todos los caminos terminan en el cruce ($a=\beta$, $\rho=1$, $S=1-\beta$). En todos, $\min m_i\ge0{,}0027>0$, y en el caso no probado, $\min m_i=0{,}0029$. Los valores coinciden con el LP en los seis casos de `exp17`.

**Proposición 8 (fase 3, tramo positivo) [D]; la estructura completa es el Teorema 9 (§10) [D].** Sea $\sigma<-2$ con todas las $\theta_i\le0$ o dos iguales.
- [D] El camino de patas existe con $m_i\in(0,1)$ para $\rho\in(0,1]$ y **llega a $\rho=0$** con $a_i>0$:
  - no puede volver a $\rho=1$, porque el cruce exigiría $K=\beta=2/|\sigma|-1<0$;
  - $a_i\to0$ es imposible por el mismo argumento que en el Teorema 7.
  - Es el tramo de $P>0$ de la estructura 5.1.
- [N] El tramo con $\rho<0$ y el bloque (`exp18` (5), 60 θ al azar con σ < −2, un tercio con dos iguales):
  - en todos, $m_i\in[0{,}005;\,0{,}97]$ hasta $\rho_T$;
  - $E(\rho)$ tiene **una única** raíz $\rho_T\in[-0{,}1442;\,-0{,}1169]\subset(-1,0)$ (corrección propia: el rango anterior, $[-0{,}139;\,-0{,}077]$, tomaba el punto de muestra antes del cambio de signo en vez de refinar la raíz; ahora se refina con brentq);
  - la densidad de $\log|X_i|$ es creciente en el bloque, que es lo que pide Wang–Wang;
  - con los casos ya probados (régimen A y el ejemplo 5.1), esto respalda que la fase 3 es siempre la estructura 5.1.
  - Ojo: cerca de σ = −2 el bloque tiene masa muy chica y la raíz se ve sólo con un muestreo fino al final del camino. Una primera versión del barrido la perdía en dos casos.
- **Resuelto en el Teorema 9 (§10):** el signo de $m_i$ con $\rho<0$ (donde $x_i<0$ y el Lema B ya no da $m_i<1$ gratis) y la ubicación de $\rho_T$ en $(-\tfrac15,-0{,}1165)$. La unicidad de $\rho_T$ no hace falta para la prueba y sigue siendo sólo numérica.

## 9. Lema C: la condición C vale siempre en la fase 2 [D, con certificado por intervalos]
**Enunciado.** En el marco normalizado con $-2<\sigma<-1$ y $|\theta_l|<1$, la condición $C$ ($m_j>0$ a lo largo del camino) vale para todo θ. Por lo tanto **el Teorema 7 vale para toda la fase 2**, sin las hipótesis de subfamilia.

*Prueba.* Por el Teorema 7, sólo falta el caso en que una $\theta_i>0$ y $\theta_j$ es el mínimo estricto. Llamemos $k$ al índice restante; entonces $\theta_k<-\theta_i<0$, porque en el marco normalizado $\theta_i+\theta_k-\theta_j\le1$ y $\theta_i+\theta_k+\theta_j=\sigma$, de donde $\theta_i+\theta_k\le(\sigma+1)/2<0$. Hay que ver que $(1-f(u_i;u_j))+(1-f(u_k;u_j))<1$.
1. **Cambio de variable.** Con $\tau_l=\theta_la_l$ vale $u_l=(2-w)\tau_l/(2-w\tau_l)$, con $w=1-\rho$, y
   $$1-f(u;v)=\mathrm{def}(\tau;\tau_v):=\frac{\rho\,(\tau-\tau_v)(1+\rho\tau)}{(1-\tau_v)(1-w\tau)(2-w\tau)}$$
   (sympy, `exp19` (C)). Para $\tau_v<\tau<1$, def es creciente en τ y creciente en $s=-\tau_v$ (porque $(\tau+s)/(1+s)$ crece si $\tau<1$). *Monotonía en τ (revisión 5, R5):* con $\rho=1-w\in(0,1]$ y $-1\le\tau_v<\tau<1$, los cuatro factores $\tau-\tau_v$, $1+\rho\tau$, $1-w\tau$ y $2-w\tau$ son positivos (porque $\rho\tau>-1$ y $w\tau<1$), así que def $>0$ y\n   $$\frac{\partial_\tau\mathrm{def}}{\mathrm{def}}=\frac1{\tau-\tau_v}+\frac{\rho}{1+\rho\tau}+\frac{w}{1-w\tau}+\frac{w}{2-w\tau}>0,$$\n   porque el primer sumando es $>0$ y los otros tres son $\ge0$.
2. **La restricción de pares, en las τ.** De $4\kappa=a_l(2-w\tau_l)$ sale $\theta_l=\tau_l(2-w\tau_l)/(4\kappa)$, y $\tau\mapsto\tau(2-w\tau)$ es creciente para $\tau<1/w$. Entonces $\theta_i+\theta_k<0$ equivale a $\tau_k<-x^*$, con $2x^*+wx^{*2}=2t-wt^2$ y $t=\tau_i$. Esto no depende de κ.
3. **Peor caso.** Como $\tau_j\ge-1$ (porque $a_j\le1$), se toma $s\le1$. Por monotonía,
   $$\mathrm{def}_i+\mathrm{def}_k\le\Phi(w,t):=\mathrm{def}(t;-1)+\mathrm{def}(-x^*;-1).$$
4. **Cota de w en el camino.** Por un lado, $S=\sum M_l\ge\sum(1-F_l(\rho))=w\bigl(\tfrac32+\tfrac{\sigma(2-w)}4\bigr)\ge\tfrac{w(1+w)}2$, porque $\rho a_l\le\rho$ y $\sigma\ge-2$. Por otro, $S\le1-\beta$, y $|\sigma|\le2-\theta_i$ (porque $\theta_j+\theta_k\ge-2$) da $1-\beta\le2(1-\theta_i)/(2-\theta_i)$. Juntando, y como $t\le\theta_i$,
   $$w\le\frac{4(1-\theta_i)}{2-\theta_i}\le\frac{4(1-t)}{2-t}.$$
5. **Certificado (`exp19_condicion_C.py`, salida en `exp19_salida.txt`).** $\Phi<1$ en $R=\{t\in[0,1),\ 0\le w\le\min(1,4(1-t)/(2-t))\}$:
   - (A) $\Phi\le0{,}7$ en $[0,\tfrac12]\times[0,1]$ (478 cajas);
   - (B) $\partial_w\Phi\le0{,}1$ en $t\in[\tfrac12,1]$ (29464 cajas). Como $\Phi(0,t)=(1+t^2)/2$, queda
     $$1-\Phi\ge\tfrac{1-t^2}2-0{,}1\cdot\tfrac{4(1-t)}{2-t}\ge(1-t)\bigl(\tfrac34-0{,}4\bigr)>0 .\ \square$$

**Por qué hizo falta la cota de w.** Sin la información del camino, la desigualdad puntual falla: el supremo de Φ en todo $[0,1)\times[0,1]$ es $\approx1{,}0197$, en el límite $t\to1$ con $w\approx0{,}542$ (por ejemplo, $\max_w\Phi(w;0{,}999)=1{,}0174$; corrección de la revisión 5, R6: antes decía $1{,}0066$ con $w\approx0{,}46$). Pero cerca de $\theta=(1,-1,-1)$ el camino es corto ($\beta\to1$), y el paso 4 lo cuantifica linealmente. Una primera cota, $w\le2\sqrt{1-\beta}$ (sacada de $K\ge\beta$), no alcanzaba, porque es de orden $\sqrt{1-t}$.

## 10. Teorema 9 (fase 3 completa) [D, con certificados por intervalos]
**Enunciado.** Sea $\sigma<-2$ en el marco normalizado, con $|\theta_l|<1$. Entonces vale la estructura 5.1: patas $(r_i,l_j,l_k)$ desde $\rho=1$ hasta un $\rho_T\in(-\tfrac15,\,-0{,}1165)$, más el bloque negativo conjuntamente mezclable con producto $-\kappa_b$, donde $\kappa_b=|\rho_T|\prod a_l(\rho_T)$. Además,
$$M_3=\int P\,dS-\kappa_b\,K_T,$$
con $K_T$ la masa del bloque. Esto incluye el régimen (A) del Teorema 3 y el ejemplo 5.1, y da una segunda prueba de ambos.

*Prueba.*
1. **Todas las $\theta_l<0$:** $\theta_i=\sigma-\theta_j-\theta_k<-2+2$.
2. **Tramo $\rho\in(0,1]$.** Es la Proposición 8, con todas las $\theta\le0$. En $\rho=0$, el Lema A da $K=\tfrac{a_l}2(1+\tfrac{|\theta_l|a_l}2)=\tfrac{|\sigma|-2}4$, así que $a_l\le(|\sigma|-2)/2\le\tfrac12$.
3. **Tramo $\rho<0$.** Mientras $m_l<1$, los $a_l$ decrecen, así que $\tau_l\in[-\tfrac12,0]$ y $u_l=(1+\rho)\tau_l/(2-w\tau_l)\in[-\tfrac{1+\rho}4,0]\subset[-\tfrac14,0]$. Con κ = 1, el Lema B se escribe
   $$m_i=\frac{(1+u_i)\bigl(\rho\textstyle\sum e+(1-u_i)(\sum p-2)\bigr)}{q_i\sum e},\qquad \kappa\rho\mu=\frac{\sum p-2}{\sum e},$$
   con $q_l=1+\rho-(1-\rho)u_l$, $p_l=(1-u_l)/q_l$ y $e_l=(1-u_l^2)/q_l$. Es una identidad algebraica, válida también con $\rho\le0$ (contra el sistema 4×4: error $6\cdot10^{-14}$, `exp20` (b)), y es finita en $\rho=0$, así que el camino cruza $\rho=0$ sin problema. `exp20` (a) certifica en la caja $\rho\in[-\tfrac15,0]$, $u\in[-\tfrac14,0]^3$, en 7475 cajas:
   - $0<m_i<1$, o sea $M_i$ crece y $l_i$ crece;
   - $\sum p>2$, o sea ρ sigue bajando;
   - $|P|$ crece, es decir, $m_i/(1+u_i)>|\rho|\bigl[(1-m_j)/(1-u_j)+(1-m_k)/(1-u_k)\bigr]$, que es $(\log|P|)'>0$ escrito con $P=r_ia_ja_k$.

   La masa no se agota antes de $\rho=-\tfrac15$: $d\log K/d\rho=\sum e/\bigl((1+\rho)(\sum p-2)\bigr)$ está acotada en la caja, así que $K>0$, y por lo tanto $a_l>0$, hasta $\rho=-\tfrac15$. La cota sale del certificado: en cada una de las finitas cajas de `exp20` (a) el intervalo de $\sum p-2$ tiene extremo inferior positivo, así que $\sum p-2\ge c>0$ en toda la caja; además $\sum e$ es continua en la caja compacta y $1+\rho\ge\tfrac45$ (revisión 5, R7).
4. **Ubicación de $\rho_T$.** Con $\lambda_0=|\rho|$, en el bloque $W_l=|X_l|/a_l\in[\lambda_0,1]$ tiene densidad $\propto1+c_lw$, con $c_l=|\theta_l|a_l\le\tfrac12$, y $E=\sum_lE[\log W_l]-\log\lambda_0$. Sea $E_0$ el valor con las $W_l$ uniformes.
   - La inclinación es creciente, así que $E\ge E_0$. Además, $E_0$ es decreciente en $(0;\,0{,}1165]$ y $E_0(0{,}1165)>0$, por intervalos. Por lo tanto $E>0$ si $|\rho|\le0{,}1165$.
   - Por la identidad de inclinación del lema de la franja, $E\le E_0+3\cdot\tfrac12\,\mathrm{Cov}_u(\log W,W)$, y en $\lambda_0=\tfrac15$ eso da $-0{,}1835+0{,}1482<0$ (`exp20` (c)).
   - Por lo tanto la primera raíz $\rho_T$ de $E$ (la más cercana a 0) está en $(-\tfrac15,-0{,}1165)$, dentro de la caja del paso 3. La unicidad no hace falta para la prueba; numéricamente la raíz es única en los 60 casos de `exp18` (5), con $\rho_T\in[-0{,}1442,\,-0{,}1169]$.
5. **Bloque.** Las masas son iguales ($K_T$, Lema A). Los rangos de $\log|X_l|$ tienen todos largo $-\log|\rho_T|$, las densidades son crecientes ($\theta_l<0$), y la condición de media vale con igualdad porque $E(\rho_T)=0$. Por Wang–Wang 2016, Teorema 3.2 y el comentario que lo sigue, el bloque es conjuntamente mezclable, como en 5.1. *Recotejado (2026-12-03, preprint del 23 de julio de 2015, math.uwaterloo.ca/~wang/papers/2015Wang-Wang-MOR.pdf):* el Teorema 3.2 dice \"Suppose that $F_1,\dots,F_n$ are $n$ distributions with decreasing densities on their respective bounded supports. Then $(F_1,\dots,F_n)$ is JM if the mean inequality (2.2) is satisfied\". Admite distribuciones distintas, cada una con su soporte, así que cubre θ distintas. El párrafo siguiente extiende la suficiencia a densidades crecientes vía $(-X_1,\dots,-X_n)$. (2.2) es $\sum a_i+\max\ell_i\le\sum\mu_i\le\sum b_i-\max\ell_i$, con $\ell_i=b_i-a_i$, y es la condición necesaria del Teorema 2.1(a).
6. **Dual y clasificación**, como en 5.1 (con el caso $\rho=0$ corregido en la revisión 3). Lo que la clasificación usa es $P$ estrictamente monótono, $l_i$ y $r_i$ monótonos (pasos 2 y 3), y $\rho_T>-1$.
7. **Esquina $(1,1,1)$, sin cuentas.** $I_i=\int_{-1}^1\varphi_i'$ es igual para los tres $i$:
   $$I=\int_{\rho_T}^1\prod_la_l\,d\rho+\kappa_b\log\frac1{|\rho_T|}>0,$$
   donde la parte de las patas es la identidad $-\int\Pi\,d\rho$ del Teorema 7 y la del bloque es $\int\!-\kappa_b/x\,dx$. Entonces $g(1,1,1)=2I>0$. Control: en el ejemplo 5.1 da $0{,}5326798+0{,}0094149=0{,}5420947$, el valor de la revisión 3. $\square$

**Resumen del mapa (marco normalizado, $|\theta_l|<1$):**

| σ | estado |
|---|---|
| $\sigma\ge-1$ | $M_3=\tfrac14$ [D] (Corolario 4) |
| $-2<\sigma<-1$ | Teorema 7 más el Lema C [D] |
| $\sigma=-2$ | [D] en $(-1,-1,0)$ (Teorema 6, $t=1$); en general el valor sale por continuidad y la estructura es [C] |
| $\sigma<-2$ | Teorema 9 [D] |

Los certificados por intervalos son `exp19` (Lema C) y `exp20` (Teorema 9). Todo lo demás es analítico.
