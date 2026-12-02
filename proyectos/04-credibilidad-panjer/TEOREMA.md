# Orden de credibilidad completo con frecuencia de la clase de Panjer: caracterización exacta

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar y probar ideas y para la verificación numérica.
Fecha: 2026-12-02. Estado de cada resultado: **[D]** demostrado en papel, **[N]** verificado numéricamente, **[L]** certificado en Lean, **[C]** conjetura.

---

## 1. Modelo y notación

Sea $\mathcal R\subset(0,\infty)$ un conjunto de Borel con al menos dos puntos. Una *previa admisible* es una probabilidad de Borel $\Pi$ con $\Pi(\mathcal R)=1$. Condicional a $R=r\in\mathcal R$:

- **Frecuencia.** Los $N_t$, $t\ge1$, son independientes, con $P(N_t=n\mid r)=p_{t,n}(r)$. Cada $r\mapsto p_{t,n}(r)$ es Borel-medible en $\mathcal R$ (G2). El soporte $\mathcal N_t=\{n:p_{t,n}(r)>0\}$ no depende de $r$: es un intervalo de enteros $\{n_0,\dots,m_t\}$ o $\{n_0,n_0+1,\dots\}$ con $n_0\in\{0,1\}$. El caso $n_0=1$ son las leyes truncadas en cero (ETNB, logarítmica, BN truncada). Además $1\in\mathcal N_t$. Escribimos
$$q_{t,n}(r):=\frac{p_{t,n+1}(r)}{p_{t,n}(r)},\qquad n,\,n+1\in\mathcal N_t .$$
En la clase $(a,b,0)$, $q_{t,n}=a_t(r)+b_t(r)/(n+1)$ para todo $n\ge0$. En la $(a,b,1)$, lo mismo vale para $n\ge1$ y $q_{t,0}$ es libre.
- **Severidad.** Los $Y_{t,k}$ son i.i.d. con densidad $\frac{1}{\mu_t r}\,g\!\big(\frac{y}{\mu_t r}\big)$, independientes de los conteos, con $\mu_t>0$ y $g$ una densidad continua y estrictamente positiva en $(0,\infty)$.
- **Historias y orden.** Las historias $h_t=(n_{1:t},y_{1:t})$ y el orden $\le_H$ son los de Park–Kim–Bae–Ahn (arXiv:2607.25623, Def. 2): $h\le_H h'$ si $n_j\le n'_j$ y $y_{j,k}\le y'_{j,k}$ para $k\le n_j$, en cada período $j$.
- **Verosimilitud.**
$$L(h\mid r)=\prod_{j=1}^t p_{j,n_j}(r)\prod_{k=1}^{n_j}\frac{1}{\mu_j r}\,g\!\Big(\frac{y_{j,k}}{\mu_j r}\Big),$$
y $m_\Pi(h)=\int L(h\mid r)\,\Pi(dr)$. Consideramos las historias con $0<m_\Pi(h)<\infty$ (así la posterior $\Pi_h(dr)=L(h\mid r)\Pi(dr)/m_\Pi(h)$ está bien definida). La predictiva es $P(S_{t+1}>x\mid h)=\int \bar F_r(x)\,\Pi_h(dr)$, donde $\bar F_r(x)=P(S_{t+1}>x\mid r)$.
- **Orden de credibilidad completo** (su Def. 3), para una previa $\Pi$: $[S_{t+1}\mid h]\le_{st}[S_{t+1}\mid h']$ para todo $t\ge1$ y todo par $h\le_H h'$ de historias admisibles.

Definimos, para $c>1$,
$$\Gamma_g(c):=\sup_{x>0}\frac{g(cx)}{g(x)}\in(0,\infty].$$

**Lema 0 [D].** $c\,\Gamma_g(c)\ge1$ para todo $c>1$.
*Prueba.* Si $g(cx)<g(x)/c$ para todo $x$, integrando queda $1/c=\int g(cx)\,dx<\frac1c\int g=1/c$, absurdo. $\square$

---

## 2. Teorema principal

**Hipótesis (P) (separación).** Para todo período $s$ y todos $r_1<r_2$ en $\mathcal R$, existe $x\ge0$ con $F_{r_2}(x)<F_{r_1}(x)$, donde $F_r(x)=P(S_s\le x\mid r)$. Dos condiciones suficientes y fáciles de verificar:
- **(P0)** $r\mapsto p_{s,0}(r)$ es estrictamente decreciente en $\mathcal R$. Alcanza con $x=0$, porque $S_s>0\iff N_s\ge1$.
- **(P0\*)** $p_{s,0}(r_1)=p_{s,0}(r_2)$ (por ejemplo $p_{s,0}\equiv0$, o $p_{s,0}$ constante); $g(x)\sim C x^{\nu-1}$ cuando $x\to0$, con $0<C,\nu<\infty$; y $\psi_s(r):=p_{s,1}(r)\,r^{-\nu}$ es estrictamente decreciente. Esto vale, por ejemplo, si $p_{s,1}$ es no creciente: el factor $r^{-\nu}$ ya es estricto. Ver el Lema 3.

(P) sólo se usa para la necesidad: dice que la frecuencia depende de verdad del efecto. La medibilidad, que la suficiencia también necesita, está pedida aparte en §1 (G2).

**Lema 3 (separación cerca de 0) [D].** Bajo (P0\*), $\dfrac{F_{r_1}(x)-F_{r_2}(x)}{x^\nu}\to\dfrac{C}{\nu\,\mu_s^{\nu}}\big(\psi_s(r_1)-\psi_s(r_2)\big)>0$ cuando $x\downarrow0$, así que (P) vale con $x$ chico.

*Prueba.* Sea $G(z)=\int_0^zg\sim Cz^\nu/\nu$. Entonces
$$F_r(x)=p_0(r)+p_1(r)\,G\big(x/(\mu_sr)\big)+R_r(x),\qquad 0\le R_r(x)\le G\big(x/(\mu_sr)\big)^2,$$
porque $\{N\ge2,\ S\le x\}\subset\{Y_1\le x,\ Y_2\le x\}$. Los términos $p_0$ se cancelan, el resto es $O(x^{2\nu})$, y $p_1(r)G(x/(\mu_sr))=\frac{C}{\nu}\mu_s^{-\nu}x^\nu\psi_s(r)(1+o(1))$. $\square$

(Verificado en `exp07`: logarítmica, BN cero-truncada y BN con $p_0\equiv\tfrac12$, con $\kappa\in\{0{,}5;\,1\}$. El cociente converge al valor predicho, y el testigo de dos puntos viola el orden en $x=10^{-3}$.)

**Teorema 1 [D].** Bajo (P), son equivalentes:

1. el orden de credibilidad completo vale para toda previa admisible;
2. vale para toda previa concentrada en dos puntos de $\mathcal R$;
3. se cumplen las dos condiciones siguientes:
   - **(C1)** (la severidad es TP2 en la escala) para todos $r_1<r_2$ en $\mathcal R$ y $0<x<x'$: $\;g(x'/r_2)\,g(x/r_1)\ \ge\ g(x'/r_1)\,g(x/r_2)$;
   - **(C2)** (la frecuencia le gana al "siniestro chico") para todo período $t$, todo $n$ con $n+1\in\mathcal N_t$ y todos $r_1<r_2$ en $\mathcal R$:
$$\frac{q_{t,n}(r_2)}{q_{t,n}(r_1)}\ \ge\ c\,\Gamma_g(c),\qquad c=\frac{r_2}{r_1}.$$

### Prueba

**Paso 1: los movimientos elementales generan $\le_H$.** Si $h\le_H h'$, se pasa de $h$ a $h'$ en dos tipos de pasos, período por período: (M1) reemplazar un monto $y_{j,k}$ ($k\le n_j$) por $y'_{j,k}\ge y_{j,k}$; (M2) agregar al final del período $j$ un siniestro de monto $y>0$, cuando su cuenta pasa de $n$ a $n+1$. Cada paso deja una historia $\le_H$-mayor, y por la fórmula de $L$ los cocientes de verosimilitud son
$$\text{(M1)}\ \ \frac{L(h^{+}\mid r)}{L(h\mid r)}=\frac{g\big(y'/(\mu_j r)\big)}{g\big(y/(\mu_j r)\big)},\qquad
\text{(M2)}\ \ \frac{L(h^{+}\mid r)}{L(h\mid r)}=T_{j,n,y}(r):=q_{j,n}(r)\,\frac{1}{\mu_j r}\,g\!\Big(\frac{y}{\mu_j r}\Big).$$
Entonces $\ell(r):=L(h'\mid r)/L(h\mid r)$ es un producto de factores de estas dos formas.

**Paso 2: (C1) y (C2) equivalen a que cada factor sea no decreciente en $\mathcal R$.**
(M1): con $x=y/\mu_j$ y $x'=y'/\mu_j$, que el factor sea no decreciente en $\mathcal R$ es exactamente (C1).
(M2): $T(r_2)\ge T(r_1)$ para todo $y>0$ equivale a
$$\frac{q(r_2)}{q(r_1)}\ \ge\ \frac{r_2}{r_1}\cdot\sup_{y>0}\frac{g\big(y/(\mu r_1)\big)}{g\big(y/(\mu r_2)\big)}=c\,\sup_{x>0}\frac{g(cx)}{g(x)}=c\,\Gamma_g(c),$$
con $x=y/(\mu r_2)$, que recorre todo $(0,\infty)$. Eso es (C2).

**Paso 3: (3) ⇒ (1).** Fijamos $\Pi$, $t$ y $h\le_H h'$ admisibles. Por los pasos 1 y 2, $\ell$ es positiva y no decreciente en $\mathcal R$, y $\int\ell\,d\Pi_h=m_\Pi(h')/m_\Pi(h)<\infty$.

(a) *La posterior crece en razón de verosimilitudes.* $d\Pi_{h'}/d\Pi_h=\ell/\int\ell\,d\Pi_h$. Si $f$ es acotada y no decreciente en $\mathcal R$, entonces
$$\int f\,d\Pi_{h'}-\int f\,d\Pi_h=\frac{\operatorname{Cov}_{\Pi_h}(f,\ell)}{\int\ell\,d\Pi_h}\ \ge 0 .$$
La covarianza es $\tfrac12\,E[(f(X)-f(X'))(\ell(X)-\ell(X'))]$, con $X,X'$ i.i.d. $\sim\Pi_h$, y el integrando es $\ge0$ porque $f$ y $\ell$ son ambas no decrecientes (desigualdad de Chebyshev).

(b) *$r\mapsto\bar F_r(x)$ es no decreciente en $\mathcal R$.* Por el Lema 0, (C2) da $q_{t+1,n}(r_2)\ge q_{t+1,n}(r_1)$. Entonces $p_{t+1,\cdot}(r_2)/p_{t+1,\cdot}(r_1)$ es no decreciente en $n$, así que $N_{t+1}\mid r_1\le_{lr}N_{t+1}\mid r_2$, y en particular $\le_{st}$. Acoplando $N\le N'$ y $Y_k=\mu r_1 Y^*_k\le\mu r_2Y^*_k$ se obtiene $S\le S'$ punto a punto. Luego $\bar F_{r_1}\le\bar F_{r_2}$.

(c) Aplicando (a) con $f=\bar F_\cdot(x)$, que es acotada y no decreciente por (b), sale $P(S_{t+1}>x\mid h)\le P(S_{t+1}>x\mid h')$ para todo $x$.

**Paso 4: (1) ⇒ (2).** Es trivial.

**Paso 5: (2) ⇒ (3).** Tomamos $r_1<r_2$ en $\mathcal R$ y la previa $\Pi=\tfrac12(\delta_{r_1}+\delta_{r_2})$. Para cualquier historia $h$ y todo $x$,
$$P(S_{t+1}\le x\mid h)=F_{r_1}(x)-w(h)\,\big[F_{r_1}(x)-F_{r_2}(x)\big],\qquad w(h)=\frac{L(h\mid r_2)}{L(h\mid r_1)+L(h\mid r_2)}.$$
Por (P) hay un $x$ con el corchete $>0$. El orden en ese $x$ obliga a $w(h')\ge w(h)$, es decir, $\ell(r_2)\ge\ell(r_1)$. Con (P0) sirve $x=0$, porque $F_r(0)=p_{t+1,0}(r)$ ya que $S>0\iff N\ge1$. Con (P0\*) sirve un $x$ chico, por el Lema 3.

Para (C2), sean $t$ y $n$ con $n+1\in\mathcal N_t$. Tomamos $h$ con $n$ siniestros en el período $t$ (con montos cualesquiera) y $h'=h$ más un siniestro de monto $y$ en el período $t$. Entonces $h\le_H h'$ y $\ell=T_{t,n,y}$, así que $T(r_2)\ge T(r_1)$ para todo $y>0$, que es (C2) por el Paso 2.

Para (C1), tomamos $h$ con un siniestro de monto $y$ en el período 1 (posible porque $1\in\mathcal N_1$) y $h'$ con ese monto subido a $y'$. $\square$

**Observaciones.**
- Con (P0), la necesidad usa sólo $x=0$: cuando falla el orden, **falla ya en la probabilidad de tener algún siniestro**. Con (P0\*) (leyes truncadas en cero, o $p_0$ constante en $r$), falla en algún $x>0$ chico.
- Si $\Gamma_g(c)=\infty$, (C2) no se cumple, y el orden falla para **toda** frecuencia.
- Si $\mathcal R$ es un intervalo no degenerado (o, en general, tiene interior no vacío; G3) y $g$ es continua, (C1) equivale a que $B(v):=\log g(e^v)$ sea cóncava. Una dirección es inmediata. Para la otra, (C1) en un intervalo da que $B(v+d)-B(v)$ no crece al trasladar $v$ en cualquier $\delta$ chico, y por lo tanto en cualquier $\delta$. Eso es concavidad en el punto medio, y con continuidad, concavidad. Si $\mathcal R$ es finito o numerable sin interior, (C1) puede valer sin que $B$ sea cóncava: sólo controla traslaciones por los $\log(r_2/r_1)$ disponibles.

---

## 3. Severidades log-cóncavas en escala logarítmica

**Lema 2 [D].** Si $B(v)=\log g(e^v)$ es cóncava, sea $\theta_0:=\lim_{v\to-\infty}B'_+(v)\in(-\infty,+\infty]$ y $\nu:=1+\theta_0$. Entonces:
(i) $\Gamma_g(c)=c^{\theta_0}$ (y $=\infty$ si $\theta_0=\infty$);
(ii) $\nu>0$;
(iii) (C1) se cumple.

*Prueba.* (i) $\log\frac{g(cx)}{g(x)}=B(v+\log c)-B(v)$, con $v=\log x$. Por concavidad, este incremento no crece en $v$ y su supremo es el límite en $-\infty$, que vale $\theta_0\log c$. (ii) Por concavidad, $B(v_0)-B(v)\le\theta_0(v_0-v)$ para $v<v_0$. Entonces $g(x)\ge g(x_0)(x/x_0)^{\theta_0}$ para $x<x_0$, y la integrabilidad de $g$ en $0$ obliga a $\theta_0>-1$. (iii) Que los incrementos no crezcan en $v$ es exactamente (C1). $\square$

Ejemplos (verificados en `exp05`):

| severidad (escala 1) | $x g'/g$ | $\nu$ |
|---|---|---|
| Gamma$(\kappa)$ | $\kappa-1-x$ | $\kappa$ |
| Weibull$(w)$ | $w-1-wx^w$ | $w$ |
| Lomax$(\alpha)$: $g=\alpha(1+x)^{-\alpha-1}$ | $-(\alpha+1)x/(1+x)$ | $1$ |
| Gamma generalizada $(\alpha,\tau)$ | $\alpha\tau-1-\tau x^\tau$ | $\alpha\tau$ |
| Lognormal | $-1-\log x/\sigma^2$ | $\infty$ |
| Gamma inversa$(\alpha)$ | $-\alpha-1+1/x$ | $\infty$ |

**Corolario 1 [D].** Bajo (P), si $B$ es cóncava, el orden vale para toda previa admisible si y sólo si, para todo período $t$ y todo $n$ con $n+1\in\mathcal N_t$,
$$r\longmapsto \frac{q_{t,n}(r)}{r^{\nu}}\quad\text{es no decreciente en }\mathcal R.$$
Con severidad lognormal o Gamma inversa ($\nu=\infty$) falla para toda frecuencia que cumpla (P0). Ahí (P0\*) no aplica, porque pide $\nu<\infty$.

---

## 4. La clase (a,b,0)

**Corolario 2 [D].** Si $B$ es cóncava con índice $\nu<\infty$ y la frecuencia del período $t$ es $(a_t(r),b_t(r),0)$, la condición del Corolario 1 para ese período equivale a:
- **soporte infinito** ($a_t\ge0$: Poisson y binomial negativa): $a_t(r)/r^\nu$ y $(a_t(r)+b_t(r))/r^\nu$ son no decrecientes en $\mathcal R$;
- **binomial** con $m_t$ fijo y probabilidad $p_t(r)$: la chance $p_t(r)/(1-p_t(r))$, dividida por $r^\nu$, es no decreciente en $\mathcal R$.

*Prueba.* En el soporte infinito, $q_n=\big(1-\tfrac1{n+1}\big)a+\tfrac1{n+1}(a+b)$ es combinación con pesos no negativos, así que basta la condición en los extremos. Recíprocamente, $n=0$ da $a+b$, y $q_n\to a$ cuando $n\to\infty$; el límite puntual de funciones no decrecientes es no decreciente. En la binomial, $q_n=\frac{m-n}{n+1}\cdot\frac{p}{1-p}$. $\square$

Casos concretos (Gamma$(\kappa)$, $\nu=\kappa$):

| frecuencia | condición exacta |
|---|---|
| Poisson$(\lambda r)$ (Thm 1 del paper) | $\kappa\le1$ |
| Poisson$(\lambda r^{\beta})$ (Thm 2 del paper) | $\beta\ge\kappa$ |
| Binomial$(m,p(r))$ | $\frac{p(r)}{(1-p(r))\,r^\kappa}$ no decreciente; p. ej. chance $c\,r^\beta$ con $\beta\ge\kappa$ |
| BN$(\rho,\ a(r))$ con $\rho$ fijo ($a+b=\rho a$) | $a(r)/r^\kappa$ no decreciente |
| BN de media $\lambda r$: $a=\frac{\lambda r}{\rho+\lambda r}$ | si $\mathcal R$ es un intervalo: $\kappa<1$ y $\sup\mathcal R\le\frac{(1-\kappa)\rho}{\kappa\lambda}$ (para $\kappa=1$ ya no vale ningún par de puntos) |

Así, los Thms 1 y 2 de Park–Kim–Bae–Ahn son **exactos**: sus condiciones suficientes también son necesarias si se pide el orden para toda previa.

**Clase de previas (G1).** El Modelo 1 del paper trabaja con previas con densidad, y la necesidad del Teorema 1 usa previas de dos puntos. Para las dos filas de Poisson el salto no hace falta: si $\beta<\kappa$, la función $\varphi=q_n r^{-\kappa}\propto r^{\beta-\kappa}$ es estrictamente decreciente, y la **Proposición 4** da la falla para **toda** previa no degenerada, con densidad o sin ella. Por eso los Thms 1 y 2 del paper también son exactos dentro de su clase de previas. Para un vínculo arbitrario sirve el siguiente lema.

**Lema 4 (aproximación por densidades) [D].** Supongamos que cada $r\mapsto p_{s,n}(r)$ es continua, que $g$ es continua, y que $r_1,r_2$ son puntos interiores de $\mathcal R$. Si la previa $\tfrac12(\delta_{r_1}+\delta_{r_2})$ viola el orden (con $P(S_{t+1}>x\mid h')<P(S_{t+1}>x\mid h)$ para ciertos $h\le_Hh'$ y $x$), entonces también lo viola $\Pi_\delta=\tfrac12(U[r_1\pm\delta]+U[r_2\pm\delta])$ para todo $\delta$ chico, que tiene densidad continua por tramos.

*Prueba.* $L(h\mid\cdot)$ y $L(h'\mid\cdot)$ son continuas y positivas. Por el lema de Scheffé, $p_{s,\cdot}(r')\to p_{s,\cdot}(r)$ en variación total cuando $r'\to r$, y la severidad de escala también es continua en $r$ en variación total; entonces $r\mapsto\bar F_r(x)$ es continua. Las predictivas bajo $\Pi_\delta$ son cocientes de integrales de funciones continuas, y tienden a las de la previa de dos puntos cuando $\delta\to0$. La desigualdad estricta se conserva. $\square$

**Agregado: los Thms 3 y 4 del paper también son exactos.** Si $\mathcal R$ es un intervalo, para Poisson$(\lambda r)$ (o CMP$(\lambda r,\nu_{\rm CMP})$, que da $q_n=\lambda r/(n+1)^{\nu_{\rm CMP}}$ y por lo tanto la misma razón $c$) la condición (C2) se reduce a $c\,\Gamma_g(c)\le c$, es decir, $\Gamma_g\le1$: $g$ no creciente. Y (C1) se reduce a que $B$ sea cóncava. Juntas son exactamente A1 del paper ($-xg'/g\ge0$ y no decreciente), o $a\le1$ con Gamma, como en su Thm 4.

**Corolario 3 (no-go) [D].** Bajo (P), con $B$ cóncava y $\nu<\infty$: si $\sup\mathcal R=\infty$ y en algún período $t$ la frecuencia es $(a,b,0)$ con soporte infinito, el orden para toda previa admisible obliga a $a_t\equiv0$ en $\mathcal R$, es decir, Poisson en ese período. En particular, **con binomial negativa (con cualquier vínculo $r\mapsto(a(r),b(r))$ que cumpla (P), incluso con $\rho$ dependiente de $r$) el orden falla para alguna previa.** (P) se cumple con (P0), por ejemplo con $\rho$ fijo y $a$ creciente, o con (P0\*), por ejemplo con $p_0$ constante y $p_1$ no creciente: es el vínculo con $p_0\equiv\tfrac12$ de la revisión, verificado en `exp07`. La previa que falla es de dos puntos. Si $p_{t,n}$ es continua en $r$ y $\mathcal R$ tiene interior, el Lema 4 da también una previa con densidad.

*Prueba.* Como $0\le a_t<1$, si $a_t(r_0)>0$ entonces $a_t(r)\ge a_t(r_0)(r/r_0)^\nu\to\infty$ (porque $\nu>0$ por el Lema 2), absurdo. $\square$

---

## 5. La clase (a,b,1)

**Corolario 4 [D].** Bajo (P), con $B$ cóncava y $\nu<\infty$: si $p_{t,k}=(a_t+b_t/k)\,p_{t,k-1}$ para $k\ge2$, con $p_{t,0}$ libre (puede ser $\equiv0$: leyes truncadas), la condición del Corolario 1 equivale a:
- si $p_{t,0}>0$: $q_{t,0}(r)/r^\nu$ no decreciente, con $q_{t,0}=p_{t,1}/p_{t,0}$. Si $p_{t,0}\equiv0$, esta condición no aparece, porque $n=0\notin\mathcal N_t$;
- **soporte infinito:** $a_t/r^\nu$ y $(a_t+b_t/2)/r^\nu$ no decrecientes, porque $a+\tfrac b{n+1}=\big(1-\tfrac2{n+1}\big)a+\tfrac2{n+1}\big(a+\tfrac b2\big)$ para $n\ge1$;
- **soporte finito** (binomial cero-modificada): la chance $/r^\nu$ no decreciente.

Si $\sup\mathcal R=\infty$ y el soporte es infinito, de nuevo $a_t\equiv0$ (en la $(a,b,1)$, $0\le a\le1$; la Sibuya tiene $a=1$ y el argumento sigue valiendo). Entonces la Poisson cero-modificada o cero-truncada (con $q_0/r^\nu$ creciente cuando $p_0>0$) es la única posibilidad. Quedan **excluidas la BN cero-modificada o truncada, la ETNB y la logarítmica**, siempre que cumplan (P).
- Para las **truncadas** ($p_0\equiv0$), (P) es (P0\*): basta que $p_{s,1}$ sea no creciente en $r$. Por ejemplo, la logarítmica con $a(r)$ no decreciente: $p_1=a/(-\log(1-a))$ es decreciente en $a$. O cualquier truncada con $N\mid r$ creciente en razón de verosimilitudes, porque entonces $p_1=1/\sum_{k\ge1}\prod q$ decrece.
- Esta parte se corrigió el 02/12 (revisión G5). Antes se afirmaba sin la versión con $x\downarrow0$ del Paso 5 (Lema 3), y la prueba con $x=0$ no cubría las truncadas.

El modelo hurdle-Poisson comonótono de Lee et al. es un caso de la Poisson cero-modificada.

---

## 6. Falla para toda previa

**Proposición 4 [D].** Supongamos $B$ cóncava, $\nu<\infty$ y $C:=\lim_{x\to0}g(x)\,x^{1-\nu}\in(0,\infty)$ (vale para Gamma, Weibull y Lomax). Si para un período $t$ y un $n$ la función $\varphi(r)=q_{t,n}(r)\,r^{-\nu}$ es **estrictamente decreciente** en $\mathcal R$ y $p_{t+1,0}$ es estrictamente decreciente, entonces para **toda** previa no degenerada $\Pi$ y toda historia $h$ con $n$ siniestros en el período $t$, $0<m_\Pi(h)<\infty$ y $\int\varphi\,d\Pi_h<\infty$, existe $y_0>0$ tal que, para todo $y\in(0,y_0)$, la historia $h^{+y}$ (agregar un siniestro de monto $y$ en el período $t$) cumple
$$P(S_{t+1}>0\mid h^{+y})<P(S_{t+1}>0\mid h).$$

*Prueba.* Escribimos $T_y(r)=q(r)\frac{1}{\mu r}g\big(\frac{y}{\mu r}\big)=C\,y^{\nu-1}\mu^{-\nu}\,\varphi(r)\,\psi\big(\frac{y}{\mu r}\big)$, con $\psi(x)=g(x)x^{1-\nu}/C$. Como $B(v)-\theta_0 v$ es no creciente (las pendientes de $B$ son $\le\theta_0$), $\psi$ es no creciente con $\psi(0^+)=1$; entonces $0<\psi\le1$ y $\psi(y/(\mu r))\to1$ cuando $y\to0$, para cada $r$. Por convergencia dominada (dominante $\varphi\in L^1(\Pi_h)$, y también $p_0\varphi$),
$$P(N_{t+1}=0\mid h^{+y})=\frac{\int p_0\,\varphi\,\psi_y\,d\Pi_h}{\int\varphi\,\psi_y\,d\Pi_h}\ \longrightarrow\ \frac{\int p_0\varphi\,d\Pi_h}{\int\varphi\,d\Pi_h}=P(N_{t+1}=0\mid h)+\frac{\operatorname{Cov}_{\Pi_h}(p_0,\varphi)}{\int\varphi\,d\Pi_h}.$$
$\Pi_h$ y $\Pi$ son equivalentes ($L>0$), así que $\Pi_h$ no es degenerada. Como $p_0$ y $\varphi$ son estrictamente decrecientes, $(p_0(X)-p_0(X'))(\varphi(X)-\varphi(X'))>0$ si $X\ne X'$, y por lo tanto la covarianza es $>0$. Por continuidad, la desigualdad estricta vale para todo $y$ chico. $\square$

**Casos.** BN de media $\lambda r$ con Gamma$(\kappa\ge1)$: $\varphi\propto r^{1-\kappa}/(\rho+\lambda r)$ es estrictamente decreciente en $(0,\infty)$. Poisson$(\lambda r)$ con Gamma$(\kappa>1)$: $\varphi\propto r^{1-\kappa}$. En los dos casos, **ninguna** previa no degenerada da el orden: la restricción $\kappa\le1$ del Thm 1 del paper es necesaria para toda previa. La integrabilidad de $\varphi$ vale, por ejemplo, si $h$ tiene algún siniestro (el factor $e^{-s/(\mu r)}$ anula la singularidad en $0$) o si $E_\Pi[R^{1-\kappa}]<\infty$.

---

## 7. Ejemplo exacto [D][N][L]

**Ejemplo 1.** $\Pi=\tfrac12(\delta_1+\delta_2)$, $N\mid r$ geométrica de media $r$ ($a=r/(1+r)$, $b=0$), $Y\mid r$ exponencial de media $r$ ($\kappa=1$). $h$: un período sin siniestros. $h'$: un siniestro de monto $y=2\log(6/5)$, de modo que $e^{-y/2}=5/6$ y $e^{-y}=25/36$. Entonces:
- $w(h)=2/5$ y $w(h')=8/23$;
- $P(S_2>0\mid h')=77/138<17/30=P(S_2>0\mid h)$;
- $E[S_2\mid h']=47/23<11/5=E[S_2\mid h]$.

La violación en $x=0$ ocurre exactamente cuando $y<2\log(3/2)$. Verificado en racionales (`exp01`) y en Lean (`lean/Contraejemplo.lean`).

---

## 8. BN de media $\lambda R$ con $\kappa<1$: falla para toda previa con densidad más allá del pico

**Teorema 5 [D].** Sean $N\mid r\sim$ BN$(\rho)$ de media $\lambda r$ en todos los períodos, $Y\mid r\sim$ Gamma$(\kappa,\text{escala }r)$ con $0<\kappa<1$, y $r^*=\frac{(1-\kappa)\rho}{\kappa\lambda}$, el máximo de $\varphi(r)=a(r)\,r^{-\kappa}$. Si existen $r_0>r^*$ y un entorno $J_0\ni r_0$ tales que $\Pi|_{J_0}$ es absolutamente continua, con densidad $\pi$ continua en $r_0$ y $\pi(r_0)>0$ (fuera de $J_0$, $\Pi$ es arbitraria, con átomos o sin ellos; G6), entonces existen $T$ e historias $h\le_H h'$ con
$$P(S_{T+1}>0\mid h')<P(S_{T+1}>0\mid h).$$
Recíprocamente, para toda previa con soporte en $(0,r^*]$ el orden vale (Corolario 2).

*Prueba.*

**(A) Datos de cada período.** Cada período tiene un siniestro de monto
$$s=r_0\Big[\frac{(\rho+1)\lambda r_0}{\rho+\lambda r_0}-(1-\kappa)\Big].$$
Es $s>0$ porque $r_0>r^*$ da $\lambda r_0>(1-\kappa)(\rho+\lambda r_0)$. Salvo constantes, la log-verosimilitud de un período es
$$\ell(r)=\log p_1(r)-\kappa\log r-\frac sr,\qquad \ell'(r)=\frac{1-\kappa}{r}-\frac{(\rho+1)\lambda}{\rho+\lambda r}+\frac{s}{r^2}.$$
Sea $F(r)=r^2\ell'(r)=(1-\kappa)r-\frac{(\rho+1)\lambda r^2}{\rho+\lambda r}+s$. Entonces $F'(r)=(1-\kappa)-(\rho+1)\big(1-\frac{\rho^2}{(\rho+\lambda r)^2}\big)$ es estrictamente decreciente, así que $F$ es estrictamente cóncava. Además $F(0^+)=s>0$ y $F(r)\to-\infty$, porque $(\rho+1)>(1-\kappa)$. Por lo tanto $F$ tiene una única raíz positiva, que es $r_0$ (por la elección de $s$), y $F'(r_0)<0$: si fuera $F'(r_0)=0$, $r_0$ sería el máximo de $F$, con $F(r_0)=0<F(0^+)$. Entonces $r_0$ es el único máximo global de $\ell$ y $\ell''(r_0)=F'(r_0)/r_0^2<0$. Además $\ell\to-\infty$ en $0$ (por $-s/r$) y en $\infty$ (por $-\rho\log r$ y $-\kappa\log r$).

**(B) Concentración.** Sea $h_T$ la historia con $T$ períodos así. Entonces $\Pi_T(dr)\propto e^{T(\ell(r)-\ell(r_0))}\pi(r)\,dr$. Las funciones $\varphi$ y $p_0(r)=(\rho/(\rho+\lambda r))^\rho$ son acotadas y $C^1$, con $\varphi'(r_0)<0$ y $p_0'<0$. Tomamos $\delta\in(0,r_0-r^*)$ tal que $J=[r_0-\delta,r_0+\delta]\subset J_0$ y que en $J$ valgan:
- $\varphi',p_0'\le-m<0$;
- $0<c_1\le\pi\le c_2$;
- $\ell(r_0)-K(r-r_0)^2\le\ell(r)\le\ell(r_0)-k(r-r_0)^2$, con $0<k\le K$ (por Taylor).

Sea $\eta=\ell(r_0)-\sup_{J^c}\ell>0$ (máximo único, continuidad y $\ell\to-\infty$ en los extremos).

Para la normalización $Z_T=\int e^{T(\ell-\ell(r_0))}d\Pi$ hay dos cotas. Por arriba, $Z_T\le c_2\sqrt{\pi/(kT)}+e^{-(T-1)\eta}\le C/\sqrt T$, porque $\int e^{\ell-\ell(r_0)}d\Pi\le1$. Por abajo, con $A=[r_0-2/\sqrt T,\,r_0-1/\sqrt T]$ y $B=[r_0+1/\sqrt T,\,r_0+2/\sqrt T]$ (ambos $\subset J$ si $T\ge4/\delta^2$), cada uno tiene masa sin normalizar $\ge c_1e^{-4K}/\sqrt T$. Entonces $\Pi_T(A),\Pi_T(B)\ge c:=c_1e^{-4K}/C$, y $\Pi_T(J^c)\le e^{-(T-1)\eta}\sqrt T/(c_1e^{-4K})$.

Con $X,X'$ i.i.d. $\sim\Pi_T$, escribimos $\operatorname{Cov}_{\Pi_T}(\varphi,p_0)=\tfrac12E[(\varphi(X)-\varphi(X'))(p_0(X)-p_0(X'))]$. El integrando es $\ge0$ en $J\times J$ y $\ge m^2(X-X')^2\ge m^2/T$ en $A\times B\cup B\times A$. Donde algún punto cae fuera de $J$, el integrando está acotado por $4\|\varphi\|_\infty\|p_0\|_\infty$. Por lo tanto
$$\operatorname{Cov}_{\Pi_T}(\varphi,p_0)\ \ge\ \frac{c^2m^2}{T}-4\|\varphi\|_\infty\|p_0\|_\infty\,\Pi_T(J^c)\ >\ 0\qquad\text{para }T\text{ grande}.$$

**(C) Siniestro chico.** Con $h=h_T$ y $h'=h_T$ más un siniestro de monto $y$ en el período $T$, se tiene $q_{T,1}=\frac{\rho+1}{2}a$, y la función $\varphi$ de la Proposición 4 es proporcional a $a(r)r^{-\kappa}$, que es acotada (y por lo tanto integrable). El paso al límite $y\to0$ de la prueba de la Proposición 4 da $P(N_{T+1}=0\mid h')\to P(N_{T+1}=0\mid h)+\operatorname{Cov}_{\Pi_T}(p_0,\varphi)/\int\varphi\,d\Pi_T$, que es estrictamente mayor que $P(N_{T+1}=0\mid h)$. $\square$

**Verificación [N]** (`exp06`, previa Gamma). $T\cdot\operatorname{Cov}$ converge al valor de Laplace $\varphi'(r_0)p_0'(r_0)/(-\ell''(r_0))>0$, y la violación aparece desde $T=20$ con $(\rho,\kappa)=(5,\,0{,}25)$, el caso que `exp03` no había roto, y desde $T=50$ con $\kappa=0{,}1$.

**Cuadro completo, BN de media $\lambda R$ con Gamma$(\kappa)$:**
- con $\kappa\ge1$, falla para toda previa no degenerada (Proposición 4);
- con $\kappa<1$:
  - vale para toda previa con soporte en $(0,r^*]$ (Corolario 2);
  - falla para toda previa con densidad continua y positiva en algún punto $>r^*$ (Teorema 5), y para toda previa no degenerada con soporte en $[r^*,\infty)$ (Proposición 4, porque ahí $\varphi$ es estrictamente decreciente);
  - **no es una dicotomía (G7).** Entre los dos casos hay previas que cumplen el orden aunque pongan masa más allá de $r^*$. Por ejemplo, con $\rho=2$, $\lambda=1$, $\kappa=\tfrac12$ ($r^*=2$), la previa de dos puntos $\{0{,}4;\ 3\}$ cumple el orden: $\varphi(3)\approx0{,}346\ge\varphi(0{,}4)\approx0{,}264$, así que (C2) vale en $\mathcal R=\{0{,}4;3\}$ y se aplica el Teorema 1.

  Lo correcto es: **falla para toda previa con densidad continua y positiva en algún punto más allá de $r^*$, en particular para toda previa Gamma, lognormal, etc., con cualquier $\kappa>0$.** La conjetura del radar R9, formulada para esas previas, queda demostrada.

## 9. Lo que queda

- Formalizar en Lean el Teorema 1 para previas de soporte finito (álgebra sobre sumas finitas) y el Corolario 3.
- Efectos aleatorios no comonótonos (el paper da un contraejemplo) y vínculos distintos para frecuencia y severidad, más allá de $\lambda(r)=r^\beta$.
- Versión dinámica (efectos que evolucionan en el tiempo), que el paper deja abierta.
