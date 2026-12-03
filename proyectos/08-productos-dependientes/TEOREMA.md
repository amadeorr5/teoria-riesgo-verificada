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

  **$M_3\approx0{,}239855$ [N].** El BRA del paper da ≈ 0,24.
- **Corrección (2026-12-02): el camino no termina en $P=0$ sino en un cruce, y después hay un bloque como en el régimen (B).** Por la simetría, $B=C$, $n_2=-p_1$ y $p_2=-n_1$, y el camino principal es **una** ecuación en $(A,B)$, $p_1|n_3|=|n_1|p_3$, o sea
  $$h(A,B)=Q_1(1-A-B)\,(1-2A)+Q_1(B)\,(1-4B)=0,\qquad 0\le B\le B_c .$$
  - La versión anterior (`exp13_cola_paridad.py`) seguía el camino hasta $p_1=0$ y dejaba una "cola" conjetural. Eso estaba mal: antes de llegar ahí, $|n_1|/p_1$ alcanza $1$ y a partir de ese punto el cuarto patrón $(-,+,-)$ tendría producto $(|n_1|/p_1)^2P>P$, así que el dual de ese camino no es factible. El rango "$|n_1|/p_1\le0{,}9995$ para $s<0{,}99$" de arriba era correcto pero cortaba justo antes del cruce, que está en $s_c=98/99$.
  - **El cruce es exacto en racionales:** $B_c=\tfrac{49}{198}$, $A_c=\tfrac{49}{99}$, y ahí $|n_1|=p_1=|n_2|=p_2=|n_3|=p_3=\beta=\tfrac1{99}$. Se verifica con `Fraction`: $F_1(-\tfrac1{99})=\tfrac{49}{198}$, $F_1(\tfrac1{99})=1-A_c-B_c$, $n_3=2A_c-1=-\tfrac1{99}$ y $p_3=1-4B_c=\tfrac1{99}$. De dónde sale: en el cruce todos los módulos valen $\beta$, así que $n_3=-\beta$ y $p_3=\beta$. Con $B=F_1(-\beta)$, la condición $p_3=1-4B=\beta$ es $\theta_1\beta^2-\beta+1-\theta_1=(\beta-1)(\theta_1\beta+\theta_1-1)=0$, de donde $\beta=(1-\theta_1)/\theta_1=\tfrac1{99}$. Las masas cierran solas, porque $F_1(\beta)-F_1(-\beta)=\beta$ (el término en $\theta$ se cancela).
  - **Bloque.** El resto es el cubo $[-\beta,\beta]^3$, de masa $\beta=\tfrac1{99}$ en cada coordenada. Reescalado a $[-1,1]$, las densidades condicionales son $(1+\theta_i\beta u)/2$, con $\theta'=(0{,}01;\,-0{,}01;\,0)$. Esas cumplen el Corolario 4 con mucho margen, así que en el bloque se toman módulos comonótonos con paridad par nivel a nivel, y el bloque aporta $\beta\cdot\beta^3\cdot\tfrac14=\beta^4/4$. Es la misma forma que el régimen (B) del Teorema 3.
  - **Valor:** $M_3=\int_0^{s_c}P\,ds+\beta^4/4=0{,}23985476$ (cuadratura; coincide con el primal y el dual de `exp10` a $10^{-7}$). Control: el resto desde $B_0=0{,}235$ vale $1{,}51991\cdot10^{-6}$ con la estructura nueva, contra $1{,}5197\cdot10^{-6}$ de la estructura vieja y $1{,}5177\cdot10^{-6}$ del LP fino (cota inferior discretizada). El orden es el esperado.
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

  Con esto, **$M_3$ para $\theta=(0{,}99;-0{,}99;0)$ es el valor de la estructura "patas más bloque de paridad" [D, N]**: $0{,}2398548$ (numérico por cuadratura; estructura y optimalidad certificadas).

**Qué falta:** nada en los dos ejemplos del paper: 5.1 y 5.2 están en [D, N]. Lo abierto es el mapa general de fases (cuál estructura vale para cada $(\theta_1,\theta_2,\theta_3)$), ver abajo.

### Hacia el mapa de fases [C]
- **Familia $\theta=(t,-t,0)$, $t\in(\tfrac12,1]$.** La cuenta del cruce de 5.2 no usa $t=0{,}99$: en el cruce todos los módulos valen $\beta$, y las tres condiciones ($n_3=-\beta$, $p_3=\beta$ y $p_1=\beta$, con $B=F_1(-\beta)$) se reducen a $t(1+\beta)=1$, o sea $\beta=(1-t)/t$. Se tiene $\beta<1$ si y sólo si $t>\tfrac12$, que es exactamente la condición $\theta_1+\theta_3-\theta_2=2t>1$ del Corolario 4. En $t=\tfrac12$ el bloque es todo el cubo y se recupera $M_3=\tfrac14$. **Conjetura:** para todo $t\in(\tfrac12,1]$ vale la estructura "patas de paridad + bloque $[-\beta,\beta]^3$", con $M_3=\int_0^{s_c}P\,ds+\beta^4/4$. Está probada [D, N] sólo en $t=0{,}99$; el resto pide repetir `exp14` en cajas de $t$, como `exp07` en el Teorema 3.
- **Conjetura de las tres fases**, coherente con todo lo probado:
  1. la región del Corolario 4, con un solo bloque y $M_3=\tfrac14$ [D];
  2. fuera de ella, con $\sum\theta_i$ no demasiado negativo, patas más un bloque **positivo** de paridad, al que se le aplica el Corolario 4 reescalado (régimen (B) del Teorema 3 y 5.2);
  3. con todas las $\theta_i$ muy negativas, patas más un bloque **negativo** log-mezclable (régimen (A) del Teorema 3 y 5.1).

  La frontera entre 2 y 3 es el punto donde el bloque positivo se achica a $\beta=0$ (en θ idénticas, $\theta=-\tfrac23$). Falta: caracterizar esa frontera para θ distintas, y ver si con violaciones mixtas (las dos condiciones del Corolario 4 violadas a la vez) aparece otra estructura. No está explorado.
