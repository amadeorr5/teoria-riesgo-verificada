# Teorema: suma mínima en orden convexo para pmf decrecientes en {0,1,2}

**Autor:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar y probar ideas numéricamente y para chequear los certificados.
**Fecha:** 2026-12-02. **Estado:** demostrado en papel. Las 9 familias paramétricas de certificados se verificaron **simbólicamente para todo G**, como polinomios en G (`experimentos/verifica_lema_P_simbolico.py`). Todos los certificados, casos sueltos incluidos, se verificaron además en aritmética exacta para G ≤ 40 (`experimentos/verifica_lema_P.py`, unos 4,8 millones de desigualdades). Como **control** (no forma parte de la prueba), la construcción se probó por LP en 755 casos al azar (`exp33`, `exp36`). Hubo una revisión independiente (`revision_teorema_A.md`) que la encontró correcta, con huecos de redacción; esos huecos se cerraron en esta versión (intento 33). **Sin Lean todavía.**

Es el caso $L_i \le 2$ de la conjetura C3 (versión discreta de Jakobsons–Han–Wang 2016) y cierra el "μ > 2" que estaba pendiente desde el intento 1.

---

## Enunciado

Sean $X_1,\dots,X_n$ variables con valores en $\{0,1,2\}$ y leyes $r_i=P(X_i=0)$, $p_i=P(X_i=1)$, $q_i=P(X_i=2)$ **no crecientes**: $r_i\ge p_i\ge q_i$. Sean
$$T=\sum_i (p_i+q_i),\qquad P=\sum_i p_i,\qquad Q=\sum_i q_i,\qquad \mu=P+2Q .$$

**Teorema A.** Entre todas las sumas $S=X_1+\dots+X_n$ con esas marginales (dependencia libre) existe una mínima en orden convexo. Además:
1. si $T\le 1$, la mínima es la del acoplamiento excluyente (a lo sumo un $X_i\neq 0$);
2. si $T>1$, existe un acoplamiento con $S\in\{\lfloor\mu\rfloor,\lceil\mu\rceil\}$ c.s. ($S\equiv\mu$ si $\mu$ es entero), y esa $S$ es la mínima.

El punto 2 es el contenido nuevo: el **Teorema T** de la bitácora, que antes estaba probado sólo para $\mu\le 2$.

## 0. Por qué alcanza con el punto 2

- **Leyes de dos puntos.** Si $V$ toma valores en $\{c,c+1\}$ con $EV=\mu$, entonces para todo entero $k$ vale $E(V-k)_+=(\mu-k)_+$. Para cualquier $Z$ entera con $EZ=\mu$, Jensen da $E(Z-k)_+\ge(\mu-k)_+$. Con igualdad de medias, dominar todas las primas stop-loss enteras implica el orden convexo (es `cx_de_stoploss` en `RiesgoVerificado/OrdenConvexoMinimo.lean`). Por lo tanto $V\le_{cx}S$ para toda suma $S$.
- **Caso $T\le 1$.** Para $k\ge 0$, $(\sum x_i-k)_+\ge\sum(x_i-k)_+$ cuando $x\ge 0$, así que $E(S-k)_+\ge\sum_i E(X_i-k)_+$. El acoplamiento excluyente, que existe porque $\sum P(X_i\ge1)\le1$, alcanza la igualdad para todo $k\ge0$. Para $k<0$ todas las sumas dan $\mu-k$.
- **$\mu$ entero con $T>1$.** Sea $f_i^\varepsilon=(1-\varepsilon)f_i+\varepsilon\delta_0$: sigue siendo no creciente, $T^\varepsilon=(1-\varepsilon)T>1$, y $\mu^\varepsilon=(1-\varepsilon)\mu\in(\mu-1,\mu)$ no es entero. Por el caso no entero hay $\pi^\varepsilon$ con $S\in\{\mu-1,\mu\}$. Por compacidad (el soporte es finito), una subsucesión converge a un $\pi$ con las marginales $f_i$ y $S\in\{\mu-1,\mu\}$; como $ES=\mu$, resulta $S=\mu$ c.s.

Desde acá: $T>1$, $\mu\notin\mathbb Z$, $c:=\lfloor\mu\rfloor$, $G:=\lfloor Q\rfloor$, $\varphi:=Q-G\in[0,1)$.

**Hechos elementales** (de $r_i\ge p_i\ge q_i$):
- (F0) $\mu\le n$, porque $p_i+2q_i\le p_i+q_i+r_i=1$ (usa $q_i\le r_i$);
- (F1) $p_i\le (1-q_i)/2$, porque $p_i\le r_i=1-p_i-q_i$;
- (F1') $p_i\le 2/3-q_i$, porque $r_i\ge 1/3$ (es la mayor de tres masas que suman 1);
- (F2) $q_i\le p_i$, de donde $P\ge Q$;
- (F3) $c\le \mu<c+1$;
- (F4) $3Q\le P+2Q<c+1$, de donde $c\ge 3G$ y $\varphi<(c+1-3G)/3$;
- (F5) $\kappa:=c-2G\ge 1$. Si $G\ge1$, $P\ge Q\ge1$ da $\mu\ge 2G+1$. Si $G=0$, $\mu=P+2\varphi>P+\varphi=T>1$.

## 1. Construcción en dos capas

**Paso 1 (los "2").** Por el teorema clásico de Bernoulli (arcos consecutivos de largo $q_i$ en el círculo $[0,1)$) existe un conjunto aleatorio $\beta\subseteq\{1..n\}$ con $P(i\in\beta)=q_i$ y $|\beta|\in\{G,G+1\}$ c.s. Se define $X_i=2$ en $\{i\in\beta\}$.

**Paso 2 (los "1").** Hace falta un conjunto aleatorio $\pi$, definido conjuntamente con $\beta$, tal que
$$\pi\cap\beta=\emptyset,\qquad P(i\in\pi)=p_i,\qquad |\pi|\in\{K_\beta-1,K_\beta\},\quad K_\beta:=c+1-2|\beta| .$$
Con eso, $X_i=1$ en $\{i\in\pi\}$ y $X_i=0$ en el resto. Las marginales son las pedidas y $S=2|\beta|+|\pi|\in\{c,c+1\}$. Nótese que $K_\beta\ge \kappa-1\ge0$.

**Lema P.** Bajo las hipótesis, ese $\pi$ existe para **cualquier** $\beta$ con las propiedades del Paso 1.

### 1.1 Reducción a dos familias de desigualdades
Se condiciona en $\beta=b$. Basta elegir probabilidades condicionales $\rho_i(b)\in[0,1]$, con $\rho_i(b)=0$ si $i\in b$, tales que
$$\textstyle\sum_i\rho_i(b)\in[K_b-1,K_b]\quad\text{y}\quad E\,\rho_i(\beta)=p_i .$$
En efecto, para cada estado $b$ se trabaja en las coordenadas de $b^c$, o sea con $x_i=0$ para $i\in b$. El politopo $\{x\in[0,1]^{b^c}: (K_b-1)_+\le\sum x\le K_b\}$ tiene vértices enteros, porque la matriz es de intervalos y por lo tanto totalmente unimodular. Si $K_b=0$, el politopo es $\{0\}$. Entonces $\rho(b)=\sum_{\pi_0} w_b(\pi_0)\,\mathbf 1_{\pi_0}$ es una mezcla de conjuntos $\pi_0\subseteq b^c$ de tamaño $K_b-1$ o $K_b$, con pesos $w_b(\pi_0)\ge0$ que suman 1. La ley conjunta es
$$P(\beta=b,\ \pi=\pi_0)=P(\beta=b)\,w_b(\pi_0).$$
Con esa ley, $\pi\cap\beta=\emptyset$ y $P(i\in\pi)=\sum_bP(b)\rho_i(b)=E\rho_i(\beta)=p_i$. La capa de los 1 se construye condicional a $\beta$, así que no hay problema de compatibilidad entre capas.

La existencia de los $\rho$ es un problema de flujo bipartito:
- ofertas exactas $p_i$ en los elementos;
- demandas en $[P(b)(K_b-1)_+,\,P(b)K_b]$ en los estados $b$;
- capacidad $P(b)$ en el arco $i\to b$ si $i\notin b$.

Se agregan una fuente $\sigma$ y un sumidero $\tau$:
- $\sigma\to i$ con cotas $[p_i,p_i]$;
- $i\to b$ con cotas $[0,P(b)]$ si $i\notin b$;
- $b\to \tau$ con cotas $[P(b)(K_b-1)_+,\,P(b)K_b]$;
- $\tau\to \sigma$ con cotas $[0,\infty)$.

Por el teorema de Hoffman, hay circulación factible si y sólo si para todo conjunto de nodos $X$ la cota inferior de lo que entra a $X$ no supera la cota superior de lo que sale. Sean $J$ los elementos y $B$ los estados que están en $X$. Hay cuatro casos:
1. Si $\tau\in X$ y $\sigma\notin X$, sale el arco $\tau\to \sigma$, de capacidad $\infty$: la condición es trivial.
2. Si $\sigma\in X$ y $\tau\notin X$, todo lo que entra tiene cota inferior 0: la condición es trivial.
3. Si $\sigma,\tau\notin X$, la condición es $p(J)\le u(B)+\mathrm{cap}(J,B^c)$. Minimizando en $B$, estado por estado, sale (U).
4. Si $\sigma,\tau\in X$, la condición es $l(B^c)\le p(J^c)+\mathrm{cap}(J,B^c)$. Con el cambio $J\leftrightarrow J^c$ y maximizando en $B^c$ sale (L).

Por lo tanto es factible si y sólo si para todo $J\subseteq\{1..n\}$:
$$\textbf{(U)}\quad P_J\le E\min\big(|J\setminus\beta|,\,K_\beta\big),\qquad \textbf{(L)}\quad P_J\ge E\big(K_\beta-1-|J^c\setminus\beta|\big)_+ ,$$
con $P_J=\sum_{i\in J}p_i$. El caso $J=\emptyset$ de (L) es la condición por estado $K_b-1\le n-|b|$, que vale porque $c<\mu\le n$ (F0).

### 1.2 Método de prueba: certificados puntuales
Se fija $J$, con $m=|J|$ y $m'=n-m$. Las variables $b=|\beta|$, $s=|\beta\cap J|$, $t=|\beta\cap J^c|$ y $h=b-G\in\{0,1\}$ son funciones del estado.

- **Átomos de (U)**: funciones de estado con $E[\cdot]\ge P_J$.
  - $A=(m-s)/2$, por (F1).
  - $A_2=2m/3-s$, por (F1').
  - $B=K_\beta-t$. Viene de $P_J\le P-Q_{J^c}$ (F2) y de $P<c+1-2Q$ (F3); $E[K_\beta-t]=c+1-2Q-Q_{J^c}$.
- **Átomos de (L)**: funciones de estado con $E[\cdot]\le P_J$.
  - $L_1=s$, por (F2).
  - $L_2=c-2b-(m'-t)/2$, porque $P\ge c-2Q$ y $P_{J^c}\le\sum_{J^c}(1-q_i)/2$.
  - $L_3=c-2b-(2m'/3-t)$, igual pero con (F1').
  - $L_4=1-b-(m'-t)/2$, porque $T>1$.
  - $L_6=b-(m'-t)/2$ y $L_7=b-(2m'/3-t)$, porque $P\ge Q$.
- **Término de holgura**: $\mathrm{Ph}=(c+1-3G)/3-h$, con $E\,\mathrm{Ph}>0$ por (F4).

Si en todo estado posible vale
$$\min(m-s,K)\ \ge\ \textstyle\sum_k\lambda_k\,\mathrm{atomo}_k+\nu\,\mathrm{Ph}\qquad(\lambda\ge0,\ \textstyle\sum\lambda_k=1,\ \nu\ge0),$$
al tomar esperanza sale (U). Para (L) se usa $W:=(c-2b-m'+t)_+\le\sum\lambda_k L_k-\nu\,\mathrm{Ph}$.

Los estados se acotan por un superconjunto:
- en (U), $b\in\{G,G+1\}$ y $0\le s\le\min(m,b)$;
- en (L), $0\le t\le\min(m',b)$.

### 1.3 Prueba de (U)
Escribimos $K=c+1-2b$, que vale $\kappa+1$ si $h=0$ y $\kappa-1$ si $h=1$.
- **(U1) $m\le 2c-4G-2$: sólo $A$.** Hace falta $m-s\le 2K$ en todo estado. El peor caso es $b=G+1$, $s=0$: $m+4G+2\le 2c$.
- **(U2) $m\ge c+1-G$: sólo $B$.** Hace falta $m-s\ge K-t$, o sea $m+s+3t\ge c+1$. El peor caso es $b=G$, $s=\min(m,G)$, y da $m+G\ge c+1$. Nótese que, como $c\ge3G$, $m\ge c+1-G$ implica $m\ge2G+1>G$, así que $s=G$ es alcanzable.
- Si $c\ge 3G+2$, (U1) y (U2) cubren todos los $m$. Quedan:
  - **$c=3G+1$, $m=2G+1$**: $\lambda_A=\frac{2G+2}{2G+3}$, $\lambda_B=\frac1{2G+3}$. Se chequea en los extremos y quiebres de $s$; la igualdad se da en $b=G+1$, $s=0$.
  - **$c=3G$, $m=2G$**: $\lambda_A=\frac{G+1}{G+2}$, $\lambda_B=\frac1{G+2}$.
  - **$c=3G$, $m=2G-1$, $G\ge3$**: $\lambda_A=\frac{2G+2}{2G+3}$, $\lambda_B=\frac1{2G+3}$.
  - **$(G,c,m)=(1,3,1)$**: $A_2+\mathrm{Ph}$. **$(2,6,3)$**: $A_2+3\,\mathrm{Ph}$.

  En (U) el lado derecho menos la cota es cóncavo en $s$, así que basta mirar los extremos $s\in\{0,\min(m,b)\}$. Así se verificó cada caso:
  - las tres familias en $G$, **simbólicamente para todo $G\ge G_0$** con `verifica_lema_P_simbolico.py`: son polinomios en $G$ con coeficientes $\ge0$ tras el corrimiento $G=G_0+y$;
  - los $G<G_0$ y los casos sueltos, **en aritmética exacta por enumeración finita de estados** con `verifica_lema_P.py`;
  - las familias generales (U1) y (U2), a mano, como arriba.

### 1.4 Prueba de (L)
$W$ es convexa en $t$ y los átomos son afines en $t$, así que basta chequear los extremos de $t$.
- **(La) $m'\ge c-G$: sólo $L_1$.** Hace falta $c-3b-m'+2t\le0$; el peor caso es $b=G$, $t=G$. Este estado es alcanzable porque $m'\ge c-G\ge2G\ge G$. Con $b=G+1$ la condición es más débil.
- **(Lb) $m'\le 2c-4G-4$: sólo $L_2$.** Hace falta $c-2b-(m'-t)/2\ge0$; el peor caso es $b=G+1$, $t=0$.
- Si $c\ge 3G+3$, (La) y (Lb) cubren todo. Quedan:
  - **$c=3G+2$, $m'=2G+1$**: $\lambda_{L_1}=\frac{G+1}{G+3}$, $\lambda_{L_2}=\frac2{G+3}$.
  - **$c=3G+1$, $m'=2G$, $G\ge2$**: $L_6$.
  - **$c=3G+1$, $m'=2G-1$, $G\ge3$**: $L_2-\tfrac32\mathrm{Ph}$.
  - **$c=3G$, $m'=2G-1$**: $L_6$.
  - **$c=3G$, $m'=2G-2$, $G\ge3$**: $L_2-\tfrac32\mathrm{Ph}$.
  - **$c=3G$, $m'=2G-3$, $G\ge4$**: $L_2-\tfrac34\mathrm{Ph}$.
  - Casos sueltos $(G,c,m')$:
    - $(0,1,0)$: $L_4$, el único lugar donde se usa $T>1$ directamente;
    - $(1,4,2)$: $\tfrac13L_1+\tfrac23L_2$;
    - $(1,4,1)$: $\tfrac23L_3+\tfrac13L_7$;
    - $(2,7,3)$: $L_7$;
    - $(1,3,0)$: $L_1$;
    - $(2,6,2)$: $L_3-2\mathrm{Ph}$;
    - $(2,6,1)$: $L_3-\mathrm{Ph}$;
    - $(3,9,3)$: $L_3-\tfrac32\mathrm{Ph}$.

Ejemplo de verificación ($c=3G$, $m'=2G-2$, $G\ge3$). En ese caso $L_2-\tfrac32\mathrm{Ph}=\tfrac12+\tfrac t2$ si $h=0$, y $=\tfrac t2$ si $h=1$. Por su parte, $W=(2-G+t)_+$ si $h=0$, y $W=(t-G)_+$ si $h=1$. Como $t\le G$, alcanza con $G\ge3$ para $h=0$; para $h=1$ vale siempre.

**Cómo se verificó (L).**
- Las seis familias en $G$: simbólicamente para todo $G\ge G_0$, con `verifica_lema_P_simbolico.py`.
- Los casos sueltos y los $G<G_0$: en aritmética exacta, por enumeración finita de estados, con `verifica_lema_P.py`. Ese script además lanza una excepción si algún $(G,c,m)$ o $(G,c,m')$ queda sin regla, así que también chequea que la partición en casos sea exhaustiva.
- (La) y (Lb): a mano, como arriba.

Con esto quedan probados el Lema P y el Teorema A. $\blacksquare$

## 2. Qué dice y qué no
- Es la **versión discreta** del teorema de JHW (2016) para densidades decrecientes, restringida al soporte $\{0,1,2\}$ y con $n$ **arbitrario**. No la encontré publicada (ver `lecturas/2026-12-02_mezclabilidad_discreta.md`).
- **La monotonía hace falta.** Con sólo $p\ge q$ la factibilidad falla (exp10: 74/300). En la prueba, (F1) y (F1') son exactamente $r\ge p$.
- **La estructura es nueva:**
  - los "2" se pueden poner como **cualquier** conjunto de Bernoulli de tamaño $\{G,G+1\}$;
  - los "1" se reparten por flujo.
  - Los intentos con arcos para $\{X_i\ge1\}$ (intentos 1, exp11–13 y exp18) fallaban porque elegían primero los "≥1".
- **No cubre $L\ge3$.** Allí la conjetura H (desigualdades de conteo) es falsa en general (intento 13), y el ~7 % de casos donde el mínimo no es "colas + dos puntos" muestra que la forma cambia.
