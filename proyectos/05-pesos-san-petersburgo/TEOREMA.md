# Pesos para los que una combinación de loterías de San Petersburgo domina a una sola

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar y probar ideas y para la verificación numérica.
Fecha: 2026-12-02. Marcas: **[D]** demostrado en papel, **[N]** verificado en aritmética exacta, **[L]** certificado en Lean, **[C]** conjetura.

## 0. Problema

Sea $X$ una lotería de San Petersburgo, $P(X=2^j)=2^{-j}$ para $j\ge1$, y sean $X_1,X_2,\dots$ copias i.i.d. de $X$. Para $\theta\in\Delta_n$ escribimos $S_\theta=\sum_i\theta_iX_i$.

Vincent (arXiv:2507.16265, Obs. 6.2) pregunta: (i) si $\bar X_k\le_{st}\bar X_\ell$ puede valer cuando $\ell/k$ no es potencia de 2; (ii) cuál es la caracterización completa de
$$\Theta_n=\{\theta\in\Delta_n:\ X\le_{st}S_\theta\}.$$
El autor plantea (i) como pregunta natural y llama "problema abierto" sólo a (ii), la caracterización de los pesos.

**Respuestas (este archivo):**
- $\Theta_n=\{\theta\in\Delta_n:\ \text{todo }\theta_i>0\text{ es de la forma }2^{-k_i}\}$ (Teorema 1).
- $\bar X_k\le_{st}\bar X_\ell\iff\ell/k\in\{1,2,4,\dots\}$ (Teorema 3).

Notación: $L(\theta)=\log_2(1/\theta)$, $\lceil\cdot\rceil$ es el techo, $d(\theta)=2^{-\lceil L(\theta)\rceil}\le\theta$, con igualdad si y sólo si $\theta$ es una potencia $2^{-k}$ ("diádico").

## 1. Lemas

**Lema 1 (criterio en los umbrales) [D].** $X\le_{st}S$, con $S\ge0$, vale si y sólo si
$$P(S\ge2^{m+1})\ \ge\ 2^{-m}\qquad\text{para todo }m\ge1,$$
más $P(S\ge2)=1$, que vale siempre que $S=S_\theta$, porque $S_\theta\ge2\sum\theta_i=2$.

*Prueba.* $\bar F_X(x)=P(X>x)$ vale $1$ en $[0,2)$ y $2^{-m}$ en $[2^m,2^{m+1})$. Para $x\in[2^m,2^{m+1})$, $P(S>x)\ge P(S\ge2^{m+1})$, así que la condición alcanza. Recíprocamente, $P(S>x)\downarrow P(S\ge2^{m+1})$ cuando $x\uparrow2^{m+1}$, así que la condición es necesaria. Además, si falla en $m$, el testigo explícito es cualquier $x\in[x^*,2^{m+1})$, con $x^*$ el mayor átomo de $S_\theta$ menor que $2^{m+1}$. Esos átomos son finitos, porque cada sumando $\theta_i2^{j}<2^{m+1}$ acota $j$. $\square$

**Lema 2 (cola de un sumando) [D].** Para $y\ge2$, $P(X\ge y)=2^{1-\lceil\log_2y\rceil}\le 2/y$. En particular,
$$P(\theta X\ge 2^{m+1})=2^{-m}\,d(\theta),$$
y el mayor valor de $\theta X$ menor que $2^{m+1}$ (si $m\ge1$) es $\rho(\theta)\,2^{m+1}$, con
$$\rho(\theta)=\theta\,2^{\lceil L(\theta)\rceil-1}\in[\tfrac12,1),$$
que **no depende de $m$** ($\rho=\tfrac12$ si $\theta$ es diádico).

*Prueba.* $\theta2^j\ge2^{m+1}\iff j\ge m+1+L(\theta)\iff j\ge m+1+\lceil L\rceil$, y $P(X\ge2^J)=2^{1-J}$. Si $\theta$ no es diádico, el mayor $j$ con $\theta2^j<2^{m+1}$ es $j^*=m+\lceil L\rceil$, que da $\rho=\theta2^{\lceil L\rceil-1}$; como $\lceil L\rceil-1<L$, resulta $\rho<1$, y $\rho\ge\tfrac12$ porque $\lceil L\rceil\ge L$. Si $\theta$ es diádico, $j^*=m+L$ y $\rho=\tfrac12$. (Se usa $j^*\ge1$, que vale para $m\ge1$.) $\square$

## 2. Teorema principal

**Teorema 1 [D].** Para todo $n\ge1$,
$$\Theta_n=\{\theta\in\Delta_n:\ \theta_i\in\{0\}\cup\{2^{-k}:k\ge0\}\ \forall i\}.$$
Equivalentemente, los pesos no nulos son los de las hojas de un árbol binario completo (igualdad de Kraft $\sum2^{-k_i}=1$). En particular, $X\le_{st}\bar X_n$ si y sólo si $n$ es una potencia de 2.

**(⊇), ya conocido en sustancia.** Si $\sum_i2^{-k_i}=1$ y $K=\max k_i$, la cantidad de hojas de profundidad $K$ es par: $\sum_i2^{K-k_i}=2^K$ y todos los términos con $k_i<K$ son pares. Se juntan dos hojas $a,b$ de profundidad $K$:
$$2^{-K}(X_a+X_b)=2^{1-K}\cdot\tfrac{X_a+X_b}{2}\ \ge_{st}\ 2^{1-K}X',$$
por $X\le_{st}(X_1+X_2)/2$ (Chen–Hu–Wang–Zou, EJOR 2025, Prop. 3) y porque $\le_{st}$ se preserva bajo escalas positivas y bajo convolución independiente. Por inducción en la cantidad de hojas, $S_\theta\ge_{st}X$. Los pesos nulos no cambian nada.

**(⊆), lo nuevo.** Sea $\theta\in\Delta_n$ con algún $\theta_i>0$ no diádico. Sacamos los ceros y suponemos todos los $\theta_i>0$; queda $n\ge2$. Definimos
$$D:=1-\sum_i d(\theta_i)>0,\qquad \rho:=\max_i\rho(\theta_i)<1,\qquad \eta:=\frac{1-\rho}{n-1}.$$
**Afirmación:** para todo $m\ge1$,
$$P(S_\theta\ge2^{m+1})\ \le\ 2^{-m}(1-D)+\frac{2^{-2m}}{2\eta^2}.\tag{$*$}$$
En consecuencia, $X\not\le_{st}S_\theta$, y el orden falla en todo $m$ con $2^{-m}<2\eta^2D$.

*Prueba de $(*)$.* Sea $x=2^{m+1}$ y sea $E=\{S_\theta\ge x\}$. Hay dos casos.
- Algún $\theta_iX_i\ge x$. Por el Lema 2 y la cota de la unión, la probabilidad es a lo sumo $\sum_i2^{-m}d(\theta_i)=2^{-m}(1-D)$.
- Ningún $\theta_iX_i\ge x$. Por el Lema 2, todos los sumandos son $\le\rho x$. Sea $M$ el mayor. Los otros $n-1$ suman $\ge x-M\ge(1-\rho)x$, así que alguno es $\ge(1-\rho)x/(n-1)=\eta x$, y también $M\ge\eta x$. Hay entonces dos índices distintos $i\ne k$ con $\theta_iX_i\ge\eta x$ y $\theta_kX_k\ge\eta x$. Por independencia y el Lema 2 ($P(X\ge y)\le2/y$, válido también para $y<2$),
$$P(\cdot)\le\sum_{i<k}\frac{2\theta_i}{\eta x}\cdot\frac{2\theta_k}{\eta x}\le\frac{4}{\eta^2x^2}\cdot\frac{(\sum\theta_i)^2}{2}=\frac{2}{\eta^2\,4^{m+1}}=\frac{2^{-2m}}{2\eta^2}.$$

Sumando los dos casos sale $(*)$. Si $2^{-m}<2\eta^2D$, entonces $(*)$ da $P(S_\theta\ge2^{m+1})<2^{-m}$, y por el Lema 1 $X\not\le_{st}S_\theta$. $\square$

**Umbral testigo explícito.** $m_0(\theta)=\min\{m\ge1:2^{-m}<2\eta^2D\}=\lfloor\log_2\frac{1}{2\eta^2D}\rfloor+1$. El orden falla en todo $m\ge m_0$ (y a veces antes). El testigo es $x\in[x^*,2^{m_0+1})$, como en el Lema 1.

**Verificación [N].** `exp01` verificó, en fracciones exactas, la cota $(*)$ para $m\le14$ (con $n=2$) y $m\le10$ (con $n=3,4$) en 79 vectores $\theta$, con 0 violaciones de la cota. En todos los no diádicos el orden falla efectivamente en $m_0$, y los de Kraft no fallan. El primer $m$ real que falla suele ser mucho menor que $m_0$.

## 3. El caso n = 2, con umbral exacto

**Teorema 2 [D].** Sea $\theta=(1-t,t)$ con $0<t<\tfrac12$.

(a) Si $t\le\tfrac14$, el orden falla en $m=1$: $P(S<4)\ge\tfrac12\cdot\tfrac78+\tfrac14\cdot\tfrac12=\tfrac9{16}>\tfrac12$.

(b) Si $t=\tfrac12-\varepsilon$ con $0<\varepsilon<\tfrac14$, entonces para todo $m\ge1$
$$P(S\ge2^{m+1})=2^{-m}-2^{-m-2}\,P\!\Big(X<\frac{\varepsilon\,2^{m+3}}{1+2\varepsilon}\Big),$$
así que el orden falla exactamente en los $m$ con $2^{m+2}>2+1/\varepsilon$. El primer umbral es
$$m^*(\varepsilon)=\min\{m\ge1:\ 2^{m+2}>2+1/\varepsilon\}.$$
Por ejemplo, $\varepsilon=2^{-k}$ da $m^*=k-1$.

*Prueba.* (a) Si $X_1=2$, entonces $S<4\iff tX_2<2+2t\Leftarrow X_2\le8$, porque $2/t+2\ge10$; probabilidad $\ge\tfrac12\cdot\tfrac78$. Si $X_1=4$, entonces $S<4\iff X_2<4$; probabilidad $\tfrac14\cdot\tfrac12$.

(b) Con $X_1=2^a$, $X_2=2^b$ se tiene $S=S_0+\varepsilon(2^a-2^b)$, donde $S_0=2^{a-1}+2^{b-1}$. Para la suma no perturbada, Chen–Hu–Wang–Zou (Prop. 3) dan $P(S_0\ge2^{m+1})=2^{-m}$; ese evento es $\{\max(a,b)\ge m+2\}\cup\{a=b=m+1\}$. Comparamos los dos eventos:
- **Ganancias** ($S_0<2^{m+1}\le S$). Requieren $a>b$ y $\max(a,b)\le m+1$. Si $a\le m$, entonces $S\le2^m(\tfrac12+\varepsilon)+2^{m-1}(\tfrac12-\varepsilon)=3\cdot2^{m-2}+\varepsilon2^{m-1}<2^{m+1}$, así que no hay ganancia. Queda $a=m+1$ y $b\le m$. Pero entonces $S\ge2^{m+1}\iff2^b(\tfrac12-\varepsilon)\ge2^{m+1}(\tfrac12-\varepsilon)\iff b\ge m+1$, absurdo. No hay ganancias.
- **Pérdidas** ($S_0\ge2^{m+1}>S$). Requieren $b>a$. Si $b\ge m+3$, entonces $S\ge(\tfrac12-\varepsilon)2^{m+3}\ge2^{m+1}$, porque $\varepsilon\le\tfrac14$. El caso $a=b$ no cambia nada. Queda $b=m+2$, $a\le m+1$, y ahí $S<2^{m+1}\iff2^{a}(\tfrac12+\varepsilon)<\varepsilon2^{m+2}\iff X_1<\varepsilon2^{m+3}/(1+2\varepsilon)$. Como este valor es $<2^{m+1}$, la restricción $a\le m+1$ es automática.

Entonces $P(S\ge2^{m+1})=2^{-m}-P(X_2=2^{m+2})\,P(X_1<c_m)$, con $P(X_2=2^{m+2})=2^{-m-2}$. Por último, $P(X<c)>0\iff c>2$, que es $\varepsilon2^{m+2}>1+2\varepsilon$. $\square$

**Verificación [N].** `exp02`: la fórmula exacta coincide con el cómputo directo en 5520 pares $(\varepsilon,m)$, y el primer $m$ que falla coincide con $m^*(\varepsilon)$ en todos los casos. Esto explica las observaciones del radar ($\varepsilon=2^{-10}\to m=9$, $2^{-12}/3\to12$, $2^{-16}\to15$). Además, (a) se verificó para 67 valores de $t\le\tfrac14$. Por simetría, $\Theta_2=\{(\tfrac12,\tfrac12),(1,0),(0,1)\}$.

## 4. Promedios: la primera pregunta de la Obs. 6.2

**Teorema 3 [D].** Para $k,\ell\ge1$: $\bar X_k\le_{st}\bar X_\ell\iff\ell/k=2^a$ con $a\ge0$.

*Prueba.* "⇐" es Chen–Hu–Wang–Zou (Prop. 3). "⇒" tiene dos casos.

**Caso $\ell/k=2^{-a}$ con $a\ge1$.** Por "⇐", $\bar X_\ell\le_{st}\bar X_k$. Si además $\bar X_k\le_{st}\bar X_\ell$, las leyes serían iguales. Pero $P(\bar X_m=2)=2^{-m}$ distingue $k$ de $\ell$.

**Caso $\log_2(\ell/k)\notin\mathbb Z$.** Tomamos $y_N=2^N/k$, un átomo de la red de $X_i/k$, y escribimos $\delta=\lceil N+\log_2(\ell/k)\rceil-(N+\log_2(\ell/k))\in(0,1)$, que no depende de $N$.
- Cota inferior: como cada sumando es $\le\bar X_k$, la unión da $P(\bar X_k\ge y_N)\ge k\,P(X\ge2^N)-\binom k2P(X\ge2^N)^2=2^{1-N}k-O(4^{-N})$.
- Cota superior para $\bar X_\ell$: $P(X/\ell\ge y_N)=P(X\ge\ell2^N/k)=2^{1-\lceil N+\log_2(\ell/k)\rceil}=2^{1-N}\,(k/\ell)\,2^{-\delta}$. Además, el mayor valor de $X/\ell$ menor que $y_N$ es $\rho\,y_N$, con $\rho<1$ fijo. Tomamos $x_N=\tfrac{1+\rho}2y_N$. El argumento de dos sumandos grandes del Teorema 1, con $x$ en lugar de $2^{m+1}$, da
$$P(\bar X_\ell>x_N)\le \ell\cdot2^{1-N}(k/\ell)2^{-\delta}+O(4^{-N})=2^{1-N}k\,2^{-\delta}+O(4^{-N}).$$
- Comparación: como $x_N<y_N$, $P(\bar X_k>x_N)\ge P(\bar X_k\ge y_N)\ge2^{1-N}k-O(4^{-N})$, que es mayor que $P(\bar X_\ell>x_N)$ para $N$ grande, porque $2^{-\delta}<1$. $\square$

**Verificación [N].** `exp03`, en fracciones exactas: para $1\le k\le5$, $1\le\ell\le6$, $k\ne\ell$, el testigo $P(\sum_kX\ge2^N)>P(\sum_\ell X\ge\ell2^N/k)$ aparece para todo $N$ a partir de 3–7 en los 20 pares con $\log_2(\ell/k)\notin\mathbb Z$. No aparece en ningún par con $\ell/k$ potencia de 2.

## 5. Comparación entre dos vectores de pesos: invariante de fase

Para $\theta>0$ llamamos **fase** de $\theta$ a $\operatorname{frac}(L(\theta))=\operatorname{frac}(\log_2(1/\theta))\in[0,1)$: dos pesos tienen la misma fase si su cociente es una potencia de 2. Para $\theta\in\Delta_n$ y $f\in[0,1)$ definimos la **masa de la fase $f$**:
$$W_\theta(f)=\sum_{i:\ \operatorname{frac}(L(\theta_i))=f}\theta_i .$$

**Teorema 4 (condición necesaria) [D].** Si $S_\theta\le_{st}S_\varphi$, entonces $W_\theta(f)=W_\varphi(f)$ para toda fase $f$.

*Prueba.* Sean $g(u)=2^{u-\lceil u\rceil}\in(\tfrac12,1]$ (de período 1, continua por izquierda) y
$$G_\theta(w)=\sum_i\theta_i\,g(w+L(\theta_i))=2^w\sum_i2^{-\lceil w+L(\theta_i)\rceil}.$$
Por el Lema 2, $P(\theta X\ge2^s)=2^{1-s}\theta\,g(s+L(\theta))$.

(1) *Cota inferior.* Como $S_\theta\ge\theta_iX_i$, la unión y Bonferroni dan $P(S_\theta\ge2^s)\ge2^{1-s}G_\theta(s)-\sum_{i<k}\frac{2\theta_i}{2^s}\frac{2\theta_k}{2^s}\ge2^{1-s}G_\theta(s)-2\cdot4^{-s}$.

(2) *Cota superior con fase fija.* Fijamos $w\in[0,1)$ y ponemos $s=N+w$. Para cada $j$, el mayor valor de $\varphi_jX$ menor que $2^s$ es $\rho_j(w)\,2^s$, con $\rho_j(w)<1$ que no depende de $N$ (como en el Lema 2). El argumento de dos sumandos grandes del Teorema 1 da $P(S_\varphi\ge2^s)\le2^{1-s}G_\varphi(w)+C_w4^{-s}$.

(3) $S_\theta\le_{st}S_\varphi$ implica $P(S_\theta\ge y)\le P(S_\varphi\ge y)$ para todo $y$ (por límite de $P(\cdot>x)$ cuando $x\uparrow y$). Con $y=2^{N+w}$ y $N\to\infty$ queda $G_\theta(w)\le G_\varphi(w)$ para todo $w$.

(4) $\int_0^1G_\theta=\sum_i\theta_i\int_0^1g=\int_0^1g=\int_0^1G_\varphi$. Una desigualdad puntual entre funciones con la misma integral obliga a igualdad casi en todas partes. Como ambas son continuas por izquierda (son escalonadas por $2^w$), $G_\theta\equiv G_\varphi$.

(5) $2^{-w}G_\theta(w)=\sum_i2^{-\lceil w+L_i\rceil}$ salta sólo en los $w_0$ con $w_0+L_i\in\mathbb Z$. Allí el término $i$ pasa de $2^{-(w_0+L_i)}=2^{-w_0}\theta_i$ a la mitad. Entonces el salto de $2^{-w}G_\theta$ en $w_0$ es $-\tfrac12\,2^{-w_0}\,W_\theta(\operatorname{frac}(-w_0))$. Como las funciones son iguales, los saltos coinciden en todo $w_0$. $\square$

**Recupera los teoremas anteriores.**
- $\theta=(1)$ tiene toda su masa en la fase $0$; entonces $X\le_{st}S_\varphi$ obliga a que todo $\varphi_j$ tenga fase $0$, es decir, sea diádico. Es el Teorema 1 (⊆).
- $\bar X_k$ tiene toda su masa en la fase de $k$; entonces $\bar X_k\le_{st}\bar X_\ell$ obliga a $\log_2(\ell/k)\in\mathbb Z$. Es el Teorema 3, salvo el signo, que se resuelve por estrictez.

**Verificación [N].** `exp05`: $P(S_\theta\ge y)\,y/2\to G_\theta(w)$ en fracciones exactas, con $N=5,7,9$ y tres $\theta$. `exp04`: en los 3 pares con masas de fase distintas, ninguno de los dos domina.

**Conjetura 5 (caracterización general) [C].** $S_\theta\le_{st}S_\varphi$ si y sólo si, dentro de cada clase de fase, los pesos de $\varphi$ se obtienen de los de $\theta$ partiendo pesos en mitades una y otra vez. Equivalentemente, a cada $\theta_i$ le corresponde un bloque de pesos de $\varphi$ que son fracciones diádicas de $\theta_i$ con suma $\theta_i$ (un árbol de Kraft escalado por $\theta_i$).
- "⇐" es un teorema: partir $cX$ en $\tfrac c2X'+\tfrac c2X''$ domina, por Chen et al., y $\le_{st}$ se preserva bajo convolución.
- "⇒" está abierta. El Teorema 4 da la igualdad de masas por clase; falta el orden de refinamiento.
- Evidencia: `exp04`, exacto hasta $y\le2^9$. En los 4 pares de refinamiento domina en la dirección predicha y no al revés. En los 3 pares con masas iguales pero refinamientos cruzados, ninguno domina.

**Actualización (02/12, `exp06`–`exp07`): la Conjetura 5 es probablemente FALSA [N].** Probé todos los vectores de Kraft con $k\le4$ y largo $\le6$ (12 vectores, 132 pares ordenados), con dominancia exacta en todos los umbrales $\le2^{10}$. Hay 9 pares que dominan **sin** que $\varphi$ refine a $\theta$. El más chico es
$$\theta=(\tfrac12,\tfrac18,\tfrac18,\tfrac18,\tfrac18)\ \le_{st}\ \varphi=(\tfrac14,\tfrac14,\tfrac14,\tfrac18,\tfrac18)\quad(\text{verificado hasta }y\le2^{13}).$$
No es una prueba: falta controlar la cola $y>2^{13}$, donde los términos de primer orden coinciden. Corrección de la revisión: justo debajo de las potencias de 2 **el término de orden $x^{-2}$ también se anula**, y el que decide es el de **tercer orden**, $(F_A-F_B)\,x^3\approx0{,}85$. La revisión verificó la dominancia exacta en todos los átomos $<2^{17}$.

*Perfil de la cola [N] (`exp09`, en la red $u=8x$, con $N=10,12,14$).* Sea $D=P(S_B\ge x)-P(S_A\ge x)$.
- Para fases $u/2^N\in[\tfrac74,2]$, $D\,u^2$ se divide por 4 cada dos pasos de $N$. Ahí el coeficiente de orden 2 es nulo y $D\asymp u^{-3}$.
- Para fases menores, $D\,u^2$ se estabiliza en un valor positivo (orden 2), o crece (orden 1, cerca de $u/2^N=1^+$).
- El mínimo de $D\,u^3$ sobre la fase vale 570, 513 y 473 para $N=10,12,14$ (diferencias 57 y 40, que decrecen). Está en la fase 1,89, 1,82 y 1,78, que se acerca a $\tfrac74$ desde arriba. En $x$, eso es $D\,x^3=D\,u^3/512\approx0{,}9$, compatible con el 0,85 de la revisión.
- Sugiere un límite positivo, sin términos logarítmicos.

**Plan de prueba de la cola (no hecho).** Hay que desarrollar $P(S\ge2^N\varphi)$ hasta orden $2^{-3N}$, uniformemente en $\varphi$. Se condiciona en los términos de tamaño $2^N$ y $2^{N-1}$ (a lo sumo tres "grandes"), con cotas explícitas para el resto. Después hay que probar:
- $c_2\equiv0$ en $[\tfrac74,2]$ y $c_2\ge\delta>0$ en el resto;
- $c_3>0$ en $[\tfrac74,2]$;
- que el resto es $\le K2^{-4N}$ con $K$ explícito.

Junto con el chequeo finito hasta $2^{17}$, eso refuta la Conjetura 5. Tampoco sale por bloques: reduciendo a $(\tfrac23,\tfrac16,\tfrac16)$ contra $(\tfrac13,\tfrac13,\tfrac13)$, ninguno de los dos domina (`exp04`).

**Conjetura 6 [C].** Dentro de la clase diádica, $S_\theta\le_{st}S_\varphi\Rightarrow\theta\succ\varphi$ (mayorización). En los 132 pares no apareció dominancia sin mayorización, y tampoco en 420 pares más ($k\le5$, largo $\le7$, umbrales $\le2^9$; `exp08_conj6_salida.txt`). En ese rango hay 50 pares con dominancia sin refinamiento. La recíproca es falsa: hay 3 pares con $\theta\succ\varphi$ sin dominancia, por ejemplo $(\tfrac12,\tfrac14,\tfrac18,\tfrac18)$ contra $(\tfrac14,\tfrac14,\tfrac14,\tfrac14)$, que falla en un umbral finito y es por lo tanto un hecho exacto. La caracterización completa sigue abierta: ni el refinamiento ni la mayorización la dan.

## 6. Qué sigue

- Probar "⇒" de la Conjetura 5. Hace falta un término de segundo orden en la cola (pares de sumandos grandes) que distinga, por ejemplo, $(\tfrac34,\tfrac18,\tfrac18)$ de $(\tfrac38,\tfrac38,\tfrac14)$.
- Lean: el Teorema 1 general (cota de la unión sobre la ley producto en $\mathbb N^n$). Ya hay certificados de instancias concretas.
