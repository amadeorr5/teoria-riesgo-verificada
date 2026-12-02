# Demostración de la conjetura de Grigutis–Jankauskas (Results Math. 77, 2022, Conjetura 1)

**Autor:** Amadeo Rodríguez Ribas (Facultad de Ciencias Económicas, Universidad de Buenos Aires; ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas, buscar literatura y verificar las cuentas.

**Estado:** demostrado. Hay dos pruebas elementales: la de §2–§5 y la directa de §7. Cada paso está chequeado con aritmética exacta (`experimentos/exp01`–`exp03`). **La prueba de §7 está formalizada en Lean 4 + Mathlib** (`lean/DeterminantesRuina.lean`): compila sin `sorry` y `#print axioms` da sólo `propext`, `Classical.choice` y `Quot.sound`.

---

## 1. Enunciado

Sea $Z$ una variable aleatoria con valores en $\mathbb N_0$, $h_k=\mathbb P(Z=k)$, $h_0>0$. Las sucesiones $x_n,y_n$ son

$$
x_0=1,\ x_1=0,\qquad y_0=0,\ y_1=1,\qquad
f_n=\frac1{h_0}\Big(f_{n-2}-\sum_{i=1}^{n-1}h_{n-i}f_i\Big)\quad(n\ge2,\ f\in\{x,y\}),
$$

y $D_n=x_ny_{n+1}-x_{n+1}y_n$.

**Conjetura 1 (Grigutis–Šiaulys 2020; Grigutis–Jankauskas 2022).** Para todo $n\ge0$,
$1\le D_{2n}\le D_{2n+2}$ y $D_{2n+3}\le D_{2n+1}\le-1$.

**Teorema.** Supongamos sólo $h_k\ge0$, $h_0>0$ y $\sum_k h_k\le1$. Existen números $\beta_j\in[h_0,1]$, $j\ge0$, tales que

$$
D_N=\frac{(-1)^N}{\beta_0\beta_1\cdots\beta_{N-1}}\qquad(N\ge0).
$$

En consecuencia, $\operatorname{sign}D_N=(-1)^N$ y $1\le|D_0|\le|D_1|\le|D_2|\le\cdots$, lo que implica la Conjetura 1. Además $|D_N|\le h_0^{-N}$.

Interpretación: $\beta_j$ es la probabilidad de que el excedente, empezando en $u=j$ y antes de arruinarse, supere por primera vez el nivel $j$ saltando a $j+2$ (y no a $j+1$). La prueba de abajo es puramente algebraica: la probabilidad sólo sirve como guía.

No hace falta $\mathbb E Z<2$: el resultado vale para cualquier ley con $h_0>0$, y también para leyes defectivas ($\sum h_k<1$).

## 2. Construcción de $\alpha_j,\beta_j$

Para matrices $2\times2$ escribimos $e_1=(1,0)$ y $e_2=(0,1)$ (vectores fila). Definimos por recursión fuerte en $j\ge0$ los números $\alpha_j,\beta_j$, las matrices

$$
S_j=\begin{pmatrix}\alpha_j&\beta_j\\ 1&0\end{pmatrix},
$$

y para $0\le i\le j$ los productos $P_{i,j}=S_iS_{i+1}\cdots S_{j-1}$, con $P_{j,j}=I$. Llamamos $c_{i,j}=(P_{i,j})_{11}$ y $d_{i,j}=(P_{i,j})_{12}$; o sea, $e_1P_{i,j}=(c_{i,j},d_{i,j})$. Las matrices $P_{i,j}$ con $i\le j$ usan sólo $S_i,\dots,S_{j-1}$, así que ya están definidas cuando se define el paso $j$. Ponemos

$$
\sigma_j=\sum_{k=2}^{j+1}h_k\,c_{j+2-k,\,j},\qquad
\tau_j=\sum_{k=2}^{j+1}h_k\,d_{j+2-k,\,j},
$$

$$
\alpha_j=\frac{h_1+\tau_j}{1-\sigma_j},\qquad \beta_j=\frac{h_0}{1-\sigma_j}.
$$

(Para $j=0$ las sumas son vacías: $\alpha_0=h_1$ y $\beta_0=h_0$.)

*Lectura probabilística.* $c_{i,j}$ y $d_{i,j}$ son las probabilidades de que, desde $u=i$ y sin ruina, el proceso entre por primera vez a $[j,\infty)$ en $j$ o en $j+1$. La fórmula de $\beta_j$ sale de condicionar en el primer siniestro $Z=k$: con $k=0$ se salta a $j+2$; con $k=1$ se llega a $j+1$; con $2\le k\le j+1$ se cae a $i=j+2-k\in[1,j]$, de donde hay que volver a $[j,\infty)$, y si se vuelve exactamente a $j$ se empieza de nuevo. Con $k\ge j+2$ hay ruina.

## 3. Lema 1 (cotas)

Para todo $j\ge0$: $\alpha_j\ge0$, $\beta_j>0$, $\alpha_j+\beta_j\le1$, $h_0\le\beta_j\le1$, y para $i\le j$: $c_{i,j},d_{i,j}\ge0$ y $c_{i,j}+d_{i,j}\le1$.

*Prueba.* Inducción fuerte en $j$. Supongamos las cotas de $S_0,\dots,S_{j-1}$. Cada $S_l$ con $l<j$ es no negativa y sus filas suman $\le1$: la primera suma $\alpha_l+\beta_l\le1$ y la segunda suma $1$. Esa propiedad (no negatividad y filas que suman $\le 1$) se conserva en los productos: si $A,B\ge0$ con $A\mathbf 1\le\mathbf 1$ y $B\mathbf 1\le\mathbf 1$, entonces $AB\mathbf 1\le A\mathbf 1\le\mathbf 1$. Por lo tanto $P_{i,j}$ también la cumple, y $c_{i,j},d_{i,j}\ge0$ con $c_{i,j}+d_{i,j}\le1$. Entonces

$$
0\le\sigma_j\le\sigma_j+\tau_j\le\sum_{k\ge2}h_k\le1-h_0-h_1 .
$$

Así $1-\sigma_j\ge h_0+h_1>0$. De ahí salen $\beta_j\le h_0/h_0=1$ (y $\beta_j\ge h_0$ porque $1-\sigma_j\le1$), $\alpha_j\ge0$ y

$$
\alpha_j+\beta_j=\frac{h_0+h_1+\tau_j}{1-\sigma_j}\le1
\iff h_0+h_1+\sigma_j+\tau_j\le1,
$$

que vale por la cadena de arriba. Además $\sigma_j+\tau_j\le 1-h_0-h_1$ usa sólo $\sum_k h_k\le1$. $\square$

## 4. Lema 2 (las filas de $P_{\cdot,N}$ resuelven la recurrencia)

Fijemos $N\ge0$. Para $0\le u\le N+1$ sea el vector fila

$$
r(u)=e_1P_{u,N}\ (u\le N),\qquad r(N+1)=e_2 .
$$

Entonces:

(a) $e_2P_{u+1,N}=r(u+2)$ para $0\le u\le N-1$;

(b) $r(u)=\alpha_u\,r(u+1)+\beta_u\,r(u+2)$ para $0\le u\le N-1$;

(c) $r(i)=c_{i,u}\,r(u)+d_{i,u}\,r(u+1)$ para $0\le i\le u\le N$;

(d) $r(u)=\sum_{k=0}^{u+1}h_k\,r(u+2-k)$ para $0\le u\le N-1$.

*Prueba.* (a) Si $u+1=N$, $e_2P_{N,N}=e_2=r(N+1)$. Si $u+1<N$, $e_2P_{u+1,N}=e_2S_{u+1}P_{u+2,N}=e_1P_{u+2,N}=r(u+2)$, porque la segunda fila de $S_{u+1}$ es $e_1$.

(b) $r(u)=e_1S_uP_{u+1,N}=(\alpha_ue_1+\beta_ue_2)P_{u+1,N}=\alpha_u r(u+1)+\beta_u r(u+2)$, usando (a).

(c) $P_{i,N}=P_{i,u}P_{u,N}$, de modo que $r(i)=(c_{i,u}e_1+d_{i,u}e_2)P_{u,N}=c_{i,u}r(u)+d_{i,u}\,e_2P_{u,N}$. Si $u<N$, por (a) (con $u-1$ en lugar de $u$, o directamente $e_2P_{u,N}=e_2S_uP_{u+1,N}=e_1P_{u+1,N}$) eso es $r(u+1)$. Si $u=N$, $e_2P_{N,N}=e_2=r(N+1)$.

(d) Separamos $k=0$, $k=1$ y $2\le k\le u+1$. Para estos últimos, $i=j+2-k$ con $j=u$ cumple $1\le i\le u$, y por (c) $r(i)=c_{i,u}r(u)+d_{i,u}r(u+1)$. Entonces

$$
\sum_{k=0}^{u+1}h_kr(u+2-k)=h_0r(u+2)+(h_1+\tau_u)\,r(u+1)+\sigma_u\,r(u).
$$

Por la definición, $h_0=(1-\sigma_u)\beta_u$ y $h_1+\tau_u=(1-\sigma_u)\alpha_u$. Con (b), el lado derecho es $(1-\sigma_u)\big(\beta_ur(u+2)+\alpha_ur(u+1)\big)+\sigma_ur(u)=(1-\sigma_u)r(u)+\sigma_ur(u)=r(u)$. $\square$

## 5. Prueba del Teorema

La recurrencia (d), con $n=u+2$, se escribe $h_0\,r(n)=r(n-2)-\sum_{i=1}^{n-1}h_{n-i}\,r(i)$ para $2\le n\le N+1$. Es la misma recurrencia lineal que definen $x_n$ e $y_n$, y como $h_0\neq0$ cada término queda determinado por los anteriores. Por linealidad e inducción en $n$,

$$
r(n)=x_n\,r(0)+y_n\,r(1)\qquad(0\le n\le N+1),
$$

donde vale para $n=0,1$ porque $(x_0,y_0)=(1,0)$ y $(x_1,y_1)=(0,1)$. Sea $M_N=\begin{pmatrix}x_N&y_N\\x_{N+1}&y_{N+1}\end{pmatrix}$ y sea $A_N$ la matriz de filas $r(0)$ y $r(1)$. Con $n=N$ y $n=N+1$ queda

$$
M_N\,A_N=\begin{pmatrix}r(N)\\ r(N+1)\end{pmatrix}=\begin{pmatrix}e_1\\ e_2\end{pmatrix}=I .
$$

Por otro lado, $A_N=P_{0,N}$. Para $N=0$ es $I=I$. Para $N\ge1$, $r(0)=e_1P_{0,N}$, y $r(1)=e_1P_{1,N}=e_2S_0P_{1,N}=e_2P_{0,N}$. Luego

$$
\det A_N=\prod_{j=0}^{N-1}\det S_j=\prod_{j=0}^{N-1}(-\beta_j),
\qquad
D_N=\det M_N=\frac1{\det A_N}=\frac{(-1)^N}{\prod_{j<N}\beta_j}.
$$

Por el Lema 1, $0<\beta_j\le1$. Entonces $|D_{N+1}|=|D_N|/\beta_N\ge|D_N|$, $|D_0|=1$ y el signo de $D_N$ es $(-1)^N$. Eso da $1\le D_{2n}\le D_{2n+2}$ y $D_{2n+3}\le D_{2n+1}\le-1$. $\blacksquare$

### Observaciones

1. **No anulación.** Ya se ve en $M_NA_N=I$, sin usar las cotas.
2. **Fórmula explícita.** $|D_N|=h_0^{-N}\prod_{j=0}^{N-1}(1-\sigma_j)$. Ejemplo: $D_2=(1-h_2)/h_0^2$, porque $\sigma_0=0$ y $\sigma_1=h_2c_{1,1}=h_2$.
3. **Desigualdad estricta.** $\beta_j<1$ si y sólo si $1-\sigma_j>h_0$. Si $h_1>0$, todas las desigualdades de la conjetura son estrictas.
4. **Asintótica (numérico, no demostrado aquí).** Con $\mathbb EZ<2$, $\beta_j\to\theta$, donde $-\theta\in(-1,0)$ es la raíz negativa de $H(s)=s^2$ (en `exp02c`: $\theta=0{,}53112887\ldots$ y $\beta_{25}$ coincide en 10 cifras). Eso concuerda con el Teorema 3 de Grigutis–Jankauskas ($|D_n|\to\infty$ como $\theta^{-n}$).
5. **Prima $\kappa$ general.** La misma prueba, con matrices compañeras $\kappa\times\kappa$
$S_j=\begin{pmatrix}p_{j,1}&\cdots&p_{j,\kappa}\\ & I_{\kappa-1} & 0\end{pmatrix}$, donde $p_{j,\kappa}=h_0/(1-\sigma_j)$ y $\det S_j=(-1)^{\kappa-1}p_{j,\kappa}$, da
$D^{(\kappa)}_N=\big((-1)^{\kappa-1}\big)^N/\prod_{j<N}p_{j,\kappa}$. Eso prueba la Conjetura 2 de la tesis de maestría de D. P. Coffman (Universidad de Vilnius, dir. A. Grigutis): no singularidad; $0<D_n\le D_{n+1}$ si $\kappa$ es impar; $0<D_{2n}\le D_{2n+2}$ y $0>D_{2n+1}\ge D_{2n+3}$ si $\kappa$ es par. Está verificado en racionales exactos para $\kappa=3,4$ (`exp02b`); la escritura detallada del caso general queda como pendiente (ver INTENTOS.md, intento 3).

## 6. Verificación numérica de cada paso

- `exp01_formula_producto.py`: $D_N\prod_{j<N}\beta_j=(-1)^N$ y la Conjetura 1 para 700 leyes (soporte hasta 7, $h_0$ chico, mucha masa en impares, $\mathbb EZ$ a ambos lados de 2), $N\le23$, en racionales exactos. Aquí $\beta_j$ se calcula independientemente, resolviendo el sistema lineal de primer paso de la cadena matada. Resultado: 0 fallas.
- `exp02_simbolico_y_kappa.py`: (a) la identidad es exacta como identidad de funciones racionales en $h_0,\dots,h_3$ simbólicos, $N\le5$; (b) caso $\kappa=3,4$; (c) límite $\beta_j\to\theta$.

## 7. Prueba directa (la formalizada en Lean)

Esta segunda prueba evita la construcción recursiva de $\alpha_j,\beta_j$: los números $c_{i,j},d_{i,j}$ se definen por fórmulas cerradas en términos de $x,y$, y se demuestra por inducción que son "probabilidades".

**Definiciones.** Para $i,j\ge0$:

$$
c_{i,j}=\frac{x_iy_{j+1}-y_ix_{j+1}}{D_j},\qquad d_{i,j}=\frac{y_ix_j-x_iy_j}{D_j},\qquad
\sigma_j=\sum_{i=1}^{j}h_{j+2-i}c_{i,j},\qquad\tau_j=\sum_{i=1}^{j}h_{j+2-i}d_{i,j}.
$$

Si $D_j\ne0$, por Cramer, $c_{i,j},d_{i,j}$ son las coordenadas de $(x_i,y_i)$ en la base $\{(x_j,y_j),(x_{j+1},y_{j+1})\}$. Además $c_{j,j}=1$, $d_{j,j}=0$, $c_{j+1,j}=0$ y $d_{j+1,j}=1$.

**Dos identidades** (sólo usan la recurrencia en $n=j$; Lean: `h0_D_succ`, `h0_cc_succ`):

$$
h_0D_{j+1}=-D_j+\sum_{i=1}^{j}h_{j+2-i}\,(x_iy_{j+1}-y_ix_{j+1}),\tag{I1}
$$
$$
h_0\,(x_jy_{j+2}-y_jx_{j+2})=-\Big(h_1D_j+\sum_{i=1}^{j}h_{j+2-i}\,(y_ix_j-x_iy_j)\Big).\tag{I2}
$$

*Prueba de (I1).* Se reemplazan $h_0x_{j+2}$ y $h_0y_{j+2}$ por la recurrencia en $h_0D_{j+1}=x_{j+1}(h_0y_{j+2})-y_{j+1}(h_0x_{j+2})$. El término $i=j+1$ de la suma se cancela. (I2) sale igual.

**Invariante** (Lean: `Inv`, `inv_all`). Para todo $j$: $D_j\ne0$ y, para $0\le i\le j$, $c_{i,j}\ge0$, $d_{i,j}\ge0$ y $c_{i,j}+d_{i,j}\le1$.

*Base.* $D_0=1$, $c_{0,0}=1$, $d_{0,0}=0$.

*Paso $j\to j+1$.* Por el invariante, $\sigma_j,\tau_j\ge0$ y $\sigma_j+\tau_j\le\sum_{k=2}^{j+1}h_k\le1-h_0-h_1$. Así $1-\sigma_j\ge h_0+h_1+\tau_j>0$. Escribiendo (I1) e (I2) con $c,d$:

$$
h_0D_{j+1}=-D_j(1-\sigma_j),\qquad h_0(x_jy_{j+2}-y_jx_{j+2})=-D_j(h_1+\tau_j).
$$

Luego $D_{j+1}\ne0$. Para $i\le j$, las identidades polinomiales (Cramer)

$$
D_j(x_iy_{j+2}-y_ix_{j+2})=(x_iy_{j+1}-y_ix_{j+1})(x_jy_{j+2}-y_jx_{j+2})+(y_ix_j-x_iy_j)D_{j+1},
\qquad y_ix_{j+1}-x_iy_{j+1}=-(x_iy_{j+1}-y_ix_{j+1})
$$

dan

$$
c_{i,j+1}=c_{i,j}\,\alpha_j+d_{i,j},\qquad d_{i,j+1}=c_{i,j}\,\beta_j,\qquad
\alpha_j=\frac{h_1+\tau_j}{1-\sigma_j}\ge0,\quad \beta_j=\frac{h_0}{1-\sigma_j}>0,
$$

con $\alpha_j+\beta_j\le1$. Entonces $c_{i,j+1},d_{i,j+1}\ge0$ y $c_{i,j+1}+d_{i,j+1}=c_{i,j}(\alpha_j+\beta_j)+d_{i,j}\le c_{i,j}+d_{i,j}\le1$. Para $i=j+1$: $c=1$, $d=0$. $\square$

**Conclusión** (Lean: `D_succ`, `grigutis_jankauskas`). $D_{j+1}=-D_j\,r_j$ con $r_j=(1-\sigma_j)/h_0\ge1$, porque $\sigma_j\le\sum_{k\ge2}h_k\le1-h_0$. Por lo tanto $D_{j+2}=D_j\,r_jr_{j+1}$, y de $D_0=1$ salen $1\le D_{2n}\le D_{2n+2}$ y $D_{2n+3}\le D_{2n+1}\le-1$. $\blacksquare$

**Enunciado en Lean** (`grigutis_jankauskas'`): para todo `h : ℕ → ℝ` con `∀ k, 0 ≤ h k`, `0 < h 0` y `∀ n, ∑ k ∈ range n, h k ≤ 1`, y para `x = xGJ h`, `y = yGJ h` (las sucesiones (5)–(6), definidas por recursión), vale `1 ≤ D (2n) ∧ D (2n) ≤ D (2n+2) ∧ D (2n+3) ≤ D (2n+1) ∧ D (2n+1) ≤ -1` para todo `n`. La versión `grigutis_jankauskas` vale para cualquier par `x, y` que cumpla la recurrencia y los valores iniciales.

## 8. Prima $\kappa\ge1$ general (Conjetura 2 de la tesis de Coffman)

**Enunciado.** Sea $\kappa\in\mathbb N$, con $h_k\ge0$, $h_0>0$ y $\sum h_k\le1$. Para $r=0,\dots,\kappa-1$, la sucesión $x^{(r)}$ cumple $x^{(r)}_n=\mathbf 1\{n=r\}$ si $n<\kappa$, y

$$h_0\,x^{(r)}_{n}=x^{(r)}_{n-\kappa}-\sum_{i=1}^{n-1}h_{n-i}\,x^{(r)}_i\qquad (n\ge\kappa).$$

Sea $v_n=(x^{(0)}_n,\dots,x^{(\kappa-1)}_n)\in\mathbb R^\kappa$ y sea $W_n=\det[v_n;v_{n+1};\dots;v_{n+\kappa-1}]$ (filas). **Teorema.** $W_n\ne0$ y

$$W_{n+1}=(-1)^{\kappa-1}\,\rho_n\,W_n,\qquad \rho_n=\frac{1-\sigma_n}{h_0}\ge1,$$

así que $W_n=\big((-1)^{\kappa-1}\big)^n\prod_{j<n}\rho_j$. Para $\kappa$ impar: $1\le W_n\le W_{n+1}$. Para $\kappa$ par: $1\le W_{2n}\le W_{2n+2}$ y $W_{2n+3}\le W_{2n+1}\le-1$. Eso es lo que pide la Conjetura 2 de Coffman (no singularidad, más (6)–(8)), con las cotas $|W_n|\ge1$ como extra.

**Prueba.** Es la de §7 con bases de $\kappa$ vectores. Invariante: $W_j\neq0$ y, para $0\le i\le j$, las coordenadas $c^{(0)}_{i,j},\dots,c^{(\kappa-1)}_{i,j}$ de $v_i$ en la base $\{v_j,\dots,v_{j+\kappa-1}\}$ son $\ge0$ y suman $\le1$. Base: $W_0=\det I=1$ y $v_0=e_0$.

Paso: la recurrencia con $n=j+\kappa$ dice que $h_0v_{j+\kappa}=v_j-\sum_{i=1}^{j+\kappa-1}h_{j+\kappa-i}v_i$. Los $v_i$ con $j+1\le i\le j+\kappa-1$ son vectores de la base. Los $v_i$ con $1\le i\le j$ se reemplazan por sus coordenadas. Con $\sigma_j=\sum_{i=1}^{j}h_{j+\kappa-i}c^{(0)}_{i,j}$ y $\tau^{(r)}_j=\sum_{i=1}^{j}h_{j+\kappa-i}c^{(r)}_{i,j}$ queda

$$(1-\sigma_j)\,v_j=h_0\,v_{j+\kappa}+\sum_{r=1}^{\kappa-1}\big(h_{\kappa-r}+\tau^{(r)}_j\big)\,v_{j+r}.$$

Como $\sum_r c^{(r)}_{i,j}\le1$, vale $\sigma_j+\sum_{r\ge1}\tau^{(r)}_j\le\sum_{k=\kappa}^{j+\kappa-1}h_k\le1-\sum_{k<\kappa}h_k$. Entonces $1-\sigma_j\ge\sum_{k<\kappa}h_k+\sum_{r\ge1}\tau^{(r)}_j\ge h_0>0$, y las coordenadas de $v_j$ en la nueva base $\{v_{j+1},\dots,v_{j+\kappa}\}$,

$$p_r=\frac{h_{\kappa-r}+\tau^{(r)}_j}{1-\sigma_j}\ (1\le r\le\kappa-1),\qquad p_\kappa=\frac{h_0}{1-\sigma_j},$$

son $\ge0$ y suman $\le1$. Para $i\le j$, reemplazando $v_j$ en $v_i=\sum_rc^{(r)}_{i,j}v_{j+r}$ se ve que las nuevas coordenadas son $\ge0$ y suman $\le c^{(0)}_{i,j}+\sum_{r\ge1}c^{(r)}_{i,j}\le1$. Para $i=j+1$ son un vector unitario. Además $W_{j+1}=\det[v_{j+1};\dots;v_{j+\kappa}]$. Sustituyendo $v_{j+\kappa}=h_0^{-1}\big((1-\sigma_j)v_j-\sum_{r\ge1}(\cdots)v_{j+r}\big)$ y llevando $v_j$ de la última fila a la primera ($\kappa-1$ transposiciones), queda $W_{j+1}=(-1)^{\kappa-1}\frac{1-\sigma_j}{h_0}W_j\ne0$. $\square$

*Verificación:* `exp02b` ($\kappa=3,4$; 40 leyes cada uno, $n\le9$, racionales exactos). Para $\kappa=2$ es el Teorema de §1, con $\beta_j=1/\rho_j$.
