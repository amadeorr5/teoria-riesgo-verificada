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

*Perfil de la cola [N] (`exp09`, en la red $u=8x$).* Sea $D=P(S_B\ge x)-P(S_A\ge x)$. El mínimo de $D\,u^3$ en $(2^N,2^{N+1}]$ es 570, 513 y 473 para $N=10,12,14$, y se acerca a la fase $\tfrac74$ desde arriba. La Proposición 7 de abajo explica el perfil completo: el orden 2 se anula en las fases $(\tfrac32,2]$ (no sólo en $[\tfrac74,2]$), y en ese tramo el orden 3 tiene ínfimo $\tfrac5{32}(\tfrac74)^3\approx0{,}837$, que se alcanza cuando la fase tiende a $\tfrac74^+$.

Tampoco sale por bloques: reduciendo a $(\tfrac23,\tfrac16,\tfrac16)$ contra $(\tfrac13,\tfrac13,\tfrac13)$, ninguno de los dos domina (`exp04`). Sí hay un par más chico: $(4,1,1,1)\le_{st}(2,2,2,1)$ (pesos sin normalizar, verificado hasta $2^{10}$). Agregando un $X$ común, de ese par sale el de arriba.

### 5.1 Desarrollo de la cola por niveles

Sea $\theta$ diádico (todo $\theta_i=2^{-k_i}$, $\sum\theta_i=1$). Cada sumando $T_i=\theta_iX_i$ es una potencia de 2, con $P(T_i\ge2^j)=2\theta_i2^{-j}$ si $2^j\ge2\theta_i$.

**Lema 5 (descomposición por niveles) [D].** Sean $m\ge0$, $\varepsilon=2^{-(m+1)}$ y el conjunto vivo $\mathcal A=\{i:T_i\ge2^{m+1}\}$. Entonces:
- los eventos $\{i\in\mathcal A\}$ son independientes, con $a_i:=P(i\in\mathcal A)=2\theta_i\varepsilon$;
- condicional a $\mathcal A$, los cocientes $T_i/2^{m+1}$, $i\in\mathcal A$, son i.i.d. con la ley de $Y=2^G$, $P(Y=2^g)=2^{-(g+1)}$, $g\ge0$, por falta de memoria. Además son independientes de los sumandos colocados, $T_i$ con $i\notin\mathcal A$.

Escribimos la suma colocada como $P=c\,2^{m+1}+p_0$, con $0\le p_0<2^{m+1}$, y el umbral como $u=v\,2^{m+1}+u_0$, con $0\le u_0<2^{m+1}$. Con $Q_k(t)=P(Y_1+\dots+Y_k\ge t)$ y $q_k(t)=P(Y_1+\dots+Y_k=t)$ vale, **exactamente**,
$$P(S_\theta\ge u)=\sum_{A',c}P(\mathcal A=A',\,c)\,Q_{|A'|}(v-c+1)+\sum_{A',c}P(\mathcal A=A',\,c,\,p_0\ge u_0)\,q_{|A'|}(v-c).$$
*Prueba.* $S\ge u$ si y sólo si $H'+c>v$, o $H'+c=v$ y $p_0\ge u_0$, donde $H'=\sum_{i\in\mathcal A}T_i/2^{m+1}$. $\square$

Los términos con $q$ se llaman de **bandera**. Se anulan si $v-c$ no es suma de $|A'|$ potencias de 2 (con $2^0=1$ permitido).

**Proposición 7 (desarrollo a tercer orden) [D].** Fijemos $L\ge3$, $v\in[2^{L-1},2^L)$ y hagamos $m\to\infty$, con $u=v2^{m+1}+u_0$ y $u_0$ arbitrario. Supongamos además que, para $0\le c\le n$, $v-c$ no es una potencia de 2 ni una suma de dos o de tres. Entonces
$$P(S_\theta\ge u)=(e_1-2e_2+3e_3)(a)\,Q_1(v+1)+(e_2-3e_3)(a)\,Q_2(v+1)+e_3(a)\,Q_3(v+1)+O(\varepsilon^4),$$
con $e_k$ las simétricas elementales y la constante de $O$ dependiente sólo de $n$.

*Prueba.* Separamos los términos del Lema 5 por $k=|A'|$:
- $k\ge4$: $P(|\mathcal A|\ge4)\le\sum_{k\ge4}e_k(a)=O(\varepsilon^4)$.
- $k=1,2,3$: $P(|\mathcal A|=k)=\sum_{j\ge k}(-1)^{j-k}\binom jk e_j(a)$, truncado en $e_3$ con error $O(\varepsilon^4)$.
- Acarreo $c\ge1$: necesita, por ejemplo, dos sumandos colocados iguales a $2^m$, o uno igual a $2^m$ y dos a $2^{m-1}$. La lista no es exhaustiva (también sirven, por ejemplo, cuatro sumandos iguales a $2^{m-1}$; observación de `revision_2.md`), pero igual vale $P(c\ge1\mid\mathcal A)=O(\varepsilon^2)$, con constante que depende sólo de $n$, que es lo único que se usa: los colocados son $\le2^m$, así que si suman $\ge2^{m+1}$ hay al menos dos $\ge2^m/(n-1)$, y cada uno lo es con probabilidad $\le2(n-1)\theta_i2^{-m}$. Si $k\ge2$, el término es $O(\varepsilon^4)$. Si $k=1$ y $c=1$, el término vale $3e_3(a)\,[Q_1(v)-Q_1(v+1)]+O(\varepsilon^4)$, y el corchete es 0 porque $v$ no es potencia de 2.
- Banderas con $k\le3$: no hay, por hipótesis. $\square$

Si $\theta$ y $\varphi$ son diádicos, $e_1(a)=2\varepsilon$ en los dos. Con $g:=Q_2-2Q_1$ y $h_3:=3Q_1-3Q_2+Q_3$, evaluadas en $t=v+1$,
$$D:=P(S_\varphi\ge u)-P(S_\theta\ge u)=4\varepsilon^2\,\Delta e_2\;g(t)+8\varepsilon^3\,\Delta e_3\;h_3(t)+O(\varepsilon^4),\qquad\Delta e_k=e_k(\varphi)-e_k(\theta).$$

**Cálculo de $g$ y $h_3$ [D].** Sea $t\in(2^{L-1},2^L]$ con fase $f=t/2^{L-1}\in(1,2]$, y sea $p=P(Y\ge t)=2^{-L}$.
- $g(t)=P(Y_1,Y_2<t,\ Y_1+Y_2\ge t)-p^2=p^2\gamma(f)$, con $\gamma(f)=2^{J+2}-4$ y $J=\lfloor\log_2\frac1{f-1}\rfloor$. Las parejas que cuentan son $(2^{L-1},2^{L-1-j})$, con $1+2^{-j}\ge f$. Por eso $\gamma\ge0$, $\gamma=0$ en $(\tfrac32,2]$ y $\gamma\ge4$ en $(1,\tfrac32]$.
- En $f\in(\tfrac32,2]$, con $\eta=f-\tfrac32$: $h_3(t)=p^3\big(24\cdot2^{-\lceil\log_2\eta\rceil}-40\big)\ge8p^3>0$. La cuenta es por inclusión–exclusión: las ternas de sumandos todos $<t$ con suma $\ge t$ son $(2^{L-1},2^{L-1},\cdot)$, $(2^{L-1},2^{L-2},2^{L-2})$ y $(2^{L-1},2^{L-2},2^j)$ con $2^j\ge t-3\cdot2^{L-2}$.

En términos de $x=f\,2^N$ (fase genérica, sin bandera), esto da
$$D\,x^2\to\Delta e_2\,f^2\gamma(f),\qquad\text{y en }f\in(\tfrac32,2]:\quad D\,x^3\to\Delta e_3\,f^3\big(24\cdot2^{-\lceil\log_2(f-3/2)\rceil}-40\big).$$
**Verificado [N]** (`exp10`, `exp11`) contra el cómputo exacto para $A,B$ con $N+3=15,17,18$. Por ejemplo, en la fase 1,45 el exacto da 0,3949 y la predicción 0,3948. En la fase 1,9 el exacto da 1,0730 y la predicción 1,0719.

**Teorema 6 (condición necesaria de segundo y tercer orden) [D].** Sean $\theta,\varphi$ diádicos. Si $S_\theta\le_{st}S_\varphi$, entonces $e_2(\theta)\le e_2(\varphi)$, es decir, $\sum\theta_i^2\ge\sum\varphi_i^2$, **y además** $e_3(\theta)\le e_3(\varphi)$, sin ninguna hipótesis sobre $e_2$.

*Historia del enunciado.* La versión anterior pedía $e_2(\theta)=e_2(\varphi)$ para la parte de orden 3. `revision_2.md` (32ec1cf) observó que en el umbral de orden 3 vale $g(t)=0$ **exactamente**, así que esa hipótesis sobra. El fortalecimiento fue verificado por una computación independiente asistida por IA: `revision_2.py`, de la revisión, y `exp16`, propio, ambos en aritmética exacta. Los chequeos internos los hicieron agentes de IA independientes; el autor revisará todo antes de cualquier envío.

*Prueba.* Sea $s$ con $2^s>n$.
- **Orden 2.** Tomamos $L=s+6$ y $v=2^{L-1}+2^{L-3}+2^{L-4}+2^s$. Restarle $c\le n<2^s$ no toca los bits $L-1$, $L-3$ y $L-4$, así que $v-c$ tiene al menos 4 unos y la Proposición 7 aplica. Además, $t=v+1\le2^{L-1}+2^{L-2}$, así que $g(t)\ge4p^2$. Si $\Delta e_2<0$, entonces $D\le-16|\Delta e_2|p^2\varepsilon^2+O(\varepsilon^3)<0$ para $m$ grande, y eso contradice la dominancia.
- **Orden 3.** Tomamos $v=2^{L-1}+2^{L-2}+2^{L-3}+2^{L-4}+2^s$: fase en $(\tfrac32,2]$ y al menos 4 unos altos. Entonces $g(t)=0$ **exactamente**, así que $D=8\varepsilon^3\Delta e_3h_3(t)+O(\varepsilon^4)$ cualquiera sea $\Delta e_2$, y $h_3(t)\ge8p^3$. Si $\Delta e_3<0$, $D<0$ para $m$ grande. $\square$

**La versión fuerte no es vacía [D, aritmética exacta].** $\theta=(\tfrac12,\tfrac18,(\tfrac1{16})^6)$ y $\varphi=(\tfrac14)^4$ tienen $\Delta e_2=\tfrac5{256}>0$ y $\Delta e_3=-\tfrac5{2048}<0$. La condición de orden 2 no descarta $S_\theta\le_{st}S_\varphi$, pero la de orden 3 sí. `exp16` da $D<0$ exacto en $u=976\cdot2^{m+1}$ (unidades de $\tfrac1{16}$), para $m=3,4,5$, con $D/\varepsilon^3$ igual a $-1{,}62$, $-1{,}52$ y $-1{,}49$ (en unidades de $10^{-10}$), que se acerca a la predicción $8\Delta e_3h_3=-1{,}455$. **Corrección a la revisión:** `revision_2.md` dice que $\theta\succ\varphi$, y no es así. En el lugar 1 de las sumas parciales, $\tfrac14<\tfrac12$; en el lugar 4, $\tfrac34<1$. Los dos vectores son incomparables por mayorización (`exp16`). Eso no afecta el ejemplo.

Como las $e_k$ son Schur-cóncavas (si $\theta\succ\varphi$, entonces $e_k(\theta)\le e_k(\varphi)$), el Teorema 6 **demuestra una consecuencia de la Conjetura 6**. `exp10`: en los 168 pares que dominan ($k\le5$, largo $\le7$), la condición $e_2$ se cumple siempre. No es suficiente: $(\tfrac12,\tfrac14,\tfrac18,\tfrac18)$ frente a $(\tfrac14)^4$ cumple $\Delta e_k\ge0$ para todo $k$ y falla en un umbral finito.

**Estado de la cola de $A\le_{st}B$.**
- **Demostrado:** $\Delta e_2=\tfrac3{64}$, $\Delta e_3=\tfrac5{256}$, $\Delta e_4=\tfrac{11}{4096}$ y $\Delta e_5=\tfrac1{8192}$, todos $>0$. Por la Proposición 7, $D>0$ para $N$ grande en toda fase sin bandera: con margen de orden 2 en $(1,\tfrac32]$, y de orden 3 en $(\tfrac32,2]$ con $D\,x^3\ge0{,}837$.
- **Falta, para cerrar la refutación de la Conjetura 5:**
  1. Las fases **con bandera**: umbrales $x$ que, a la escala del corte, están a distancia $O(2^m)$ de una suma de a lo sumo 3 potencias de 2 (por ejemplo $x\approx2^N$, $\tfrac32\,2^N$, $\tfrac74\,2^N$). Ahí los términos con $q_k$ dependen de $u_0$ a través de colas de sumas más chicas, como $\sum_i\theta_iP(S_{-i}\ge u_0)$. Hay que mostrar que esas comparaciones ponderadas también son $\ge0$ (sus primeros órdenes son $2\Delta e_2$, $3\Delta e_3$ y $4\Delta e_4$, todos $>0$). Es la misma técnica, aplicada recursivamente, con profundidad acotada por $n$.
  2. Las constantes explícitas del $O(\varepsilon^4)$.
  3. El chequeo finito hasta el $N$ en que esas constantes alcanzan.

### 5.2 El núcleo $(4,1,1,1)\le_{st}(2,2,2,1)$ y lo que falta para cerrar la cola

**Lema 8 (convolución) [D, estándar].** Si $U\le_{st}V$ y $Z$ es independiente de los dos, entonces $U+Z\le_{st}V+Z$ (Shaked–Shanthikumar, *Stochastic Orders*, Thm. 1.A.3(b); por acoplamiento). Por eso, si vale el núcleo $4X_1+X_2+X_3+X_4\le_{st}2Y_1+2Y_2+2Y_3+Y_4$, sumando un $X$ independiente y dividiendo por 8 sale $A\le_{st}B$, y con eso la refutación de la Conjetura 5.

**Estado del núcleo.**
- [N] Dominancia exacta en todos los umbrales enteros $u\le2^{16}$ (`exp13`).
- [D] $\Delta e_2=3$ y $\Delta e_3=e_3(2,2,2,1)-e_3(4,1,1,1)=20-13=7$, ambos $>0$. Por la Proposición 7, la cola es positiva en toda fase sin bandera para $N$ grande.

**Mezclas de bandera.** En el Lema 5, los términos con $q_k$ agrupan, a orden dominante, como $(2\varepsilon)^kq_k(v-c)\,G_k(u_0)$, con $G_k(t)=\sum_{|T|=k}w^T f_{M\setminus T}(t)\big|_B-\big|_A$ y $f_M(t)=P(S_M\ge t)$. Para el núcleo:
$$G_1=6f_{221}+f_{222}-4f_{111}-3f_{411},\qquad G_2=12f_{21}+6f_{22}-12f_{11}-3f_{41},\qquad G_3=12f_2-4f_1-f_4 .$$
- [D] $G_3\ge0$, por forma cerrada: vale 7, 9, 4 y 2 en $t\le2$, $(2,4]$, $(4,8]$ y $(8,16]$, y $32/2^{\lceil\log_2t\rceil}$ para $t>16$.
- [N] $G_1\ge0$, con $t\,G_1(t)\ge6{,}18$ para $64\le t\le2^{16}$. $G_2>0$ en todo $t\le2^{16}$, con mínimo $6{,}4\cdot10^{-4}$ en $t=49153$, es decir, $t\,G_2\approx31{,}5$.
- Los primeros órdenes de $G_1$ y $G_2$ son $2\Delta e_2=6$ y $21$, positivos.

**Lo que falta (no hecho) [C].** Hay que demostrar $G_1\ge c_1/t$ y $G_2\ge c_2/t$ para todo $t$, con la misma técnica de niveles un nivel más abajo:
- $G_1$ es de 3 términos; sus banderas llevan a mezclas de 2 términos, y de ahí a 1 término, en forma cerrada.
- $G_2$ es de 2 términos.

Hay que hacer explícitas las constantes de los restos $O(\varepsilon^{k+1})$ en cada nivel, y elegir el corte $m$ según la zona:
- cerca de $x=2^N+r$ con $r\ll2^N$, un corte alto, donde la bandera de orden 1 da $\approx2\varepsilon p\,G_1(r)>0$;
- en las fases sin bandera, un corte con $L$ fijo.

Después se chequea en forma exacta hasta el $N$ que pidan las constantes. Es mecánico, pero largo, y no lo terminé. Por ahora, **la refutación de la Conjetura 5 sigue siendo numérica** (exacta hasta $2^{17}$, con la cola demostrada sólo en las fases sin bandera).

### 5.3 Identidad de redondeo y el obstáculo del acoplamiento (intento 12)

**Lema 9 (redondeo) [D, con la hipótesis corregida].** Sea $G=\sum_j\beta_jf_{M_j}$ una mezcla con signo, **con $|M_j|\le4$ para todo $j$**. El núcleo cumple esa hipótesis. Tomamos un corte $m$ con $2^{m+1}\ge2\max w$, $u=v2^{m+1}+u_0$, $0<u_0<2^{m+1}$ y $v\ge2^{L-1}>n$. Entonces
$$G(u)=G\big((v+1)2^{m+1}\big)+\sum_{k\ge1}q_k(v)\,(2\varepsilon)^k\big[G_k(u_0)-G_k(2^{m+1})\big]+\sum_{k\ge1}q_k(v-1)\,F_{k,1}(u_0),$$
donde $G_k=\sum_j\beta_j\sum_{|T|=k}w^Tf_{M_j\setminus T}$ y
$$F_{k,1}(u_0)=\sum_j\beta_j\sum_{|T|=k}\Big(\prod_{T}a\Big)\,P\big(\text{todos los }R\le2^m,\ S_R\ge2^{m+1}+u_0\big),\qquad R=M_j\setminus T .$$
*Prueba.* Restamos las dos versiones del Lema 5. Los términos con $Q$ coinciden, porque $Q_k(v-c+1)$ es lo mismo en $u$ y en el punto redondo con bandera verdadera. Para la bandera con $c=0$:
$$P(\text{todos los }R\le2^m,\ u_0\le S_R<2^{m+1})=f_R(u_0)-f_R(2^{m+1}),$$
porque si algún sumando es $\ge2^{m+1}$, los dos eventos $\{S_R\ge u_0\}$ y $\{S_R\ge2^{m+1}\}$ ocurren. El término con $k=0$ se anula porque $v>c$. Si $k\ge1$, quedan $|R|\le3$ sumandos colocados, todos $\le2^m$, así que $S_R<2^{m+2}$ y sólo hay acarreo $c\in\{0,1\}$; por eso basta el término $c=1$ sin cota superior. $\square$ (Verificado en forma exacta, con diferencia 0, en 40 casos al azar del núcleo: `exp15`.)

*Corrección (`revision_2.md`, 32ec1cf).* Sin la hipótesis $|M_j|\le4$, el enunciado anterior es **falso**: con $|R|\ge4$ puede haber $c\ge2$. Contraejemplo: la mezcla $(2,2,1,1,1,1)-(4,1,1,1,1)$ con $m=3$, $v=11$ y $u_0=4$ da una diferencia de $-\tfrac{15}{2097152}$. La forma general correcta reemplaza el último sumando por
$$\sum_{k\ge1}\sum_{c\ge1}q_k(v-c)\,F_{k,c}(u_0),\qquad F_{k,c}(u_0)=\sum_j\beta_j\sum_{|T|=k}\Big(\prod_Ta\Big)P\big(\text{todos los }R\le2^m,\ c\,2^{m+1}+u_0\le S_R<(c+1)2^{m+1}\big).$$
`exp16` (propio) reproduce el contraejemplo en forma exacta. La forma corregida da diferencia 0 en ese caso y en una grilla de 24 casos con $|M|=5,6$; la literal falla en los 24. El núcleo con $|M|=4$ da 0. El Teorema 6 no usa el Lema 9: sólo usa la Proposición 7 y el Lema 5.

Los valores en puntos redondos $G(v'2^{m+1})$ son **funciones racionales exactas de $\varepsilon$** para cada $v'$ fijo. Así, la cola se reduce a las banderas.

**Obstáculo encontrado [N, `exp14`].** El plan de §5.2, que pedía probar por separado $G_k\ge c_k/t$, **no alcanza**.
- En $v=2^{L-1}$ y $u_0$ chico (por ejemplo $u=2^N+1$):
  - el punto redondo aporta $+24p\varepsilon^2-48p^2\varepsilon^2$;
  - la bandera $k=1$ aporta $2\varepsilon p\,[G_1(u_0)-12\varepsilon]$, y $G_1(t)=0$ para $t\le6$, así que deja un déficit $-24p\varepsilon^2$;
  - lo compensa la bandera $k=2$: $q_2(2^{L-1})=4p^2$ y $G_2(1)=3$, que suman $+48p^2\varepsilon^2$.
- El resultado es de **tercer orden**: $4^N G(2^N+1)$ vale 0,43, 0,109 y 0,027 para $N=10,12,14$.
- Por lo tanto las banderas de distinto $k$ se **acoplan**. Hay que probar la positividad de la mezcla combinada $H(t)=\sum_kq_k(v)(2\varepsilon)^kG_k(t)$, con coeficientes que dependen de $\varepsilon$ y $p$, a su vez por niveles. Eso da una recursión con varios parámetros de escala ($\varepsilon,\varepsilon'',\dots$, con $\varepsilon''\ge\varepsilon$), de profundidad $\le4$.

Es finita, pero no es la verificación univariada que suponía el plan.

**Observación que podría simplificar todo [N].** En $j\le16$, $G$, $G_1$ y $G_2$ alcanzan su mínimo de cada bloque $(2^{j-1},2^j]$ exactamente en el extremo derecho $2^j$. Si eso se demuestra para $G$ ("mínimo en el borde del bloque"), la dominancia del núcleo se reduce a $G(2^j)\ge0$, que es una función racional explícita de $2^{-j}$ más un chequeo finito. No encontré una prueba: el primer orden de la diferencia de bloque es $\varepsilon[G_1(r)-G_1(2^N)]$, y es negativo para $r$ chico, con el mismo acoplamiento.

**Conjetura 6 [C].** Dentro de la clase diádica, $S_\theta\le_{st}S_\varphi\Rightarrow\theta\succ\varphi$ (mayorización). En los 132 pares no apareció dominancia sin mayorización, y tampoco en 420 pares más ($k\le5$, largo $\le7$, umbrales $\le2^9$; `exp08_conj6_salida.txt`). En ese rango hay 50 pares con dominancia sin refinamiento. La recíproca es falsa: hay 3 pares con $\theta\succ\varphi$ sin dominancia, por ejemplo $(\tfrac12,\tfrac14,\tfrac18,\tfrac18)$ contra $(\tfrac14,\tfrac14,\tfrac14,\tfrac14)$, que falla en un umbral finito y es por lo tanto un hecho exacto. La caracterización completa sigue abierta: ni el refinamiento ni la mayorización la dan. El Teorema 6 (§5.1) demuestra una consecuencia de esta conjetura a segundo y tercer orden.

## 6. Qué sigue

- Probar "⇒" de la Conjetura 5. Hace falta un término de segundo orden en la cola (pares de sumandos grandes) que distinga, por ejemplo, $(\tfrac34,\tfrac18,\tfrac18)$ de $(\tfrac38,\tfrac38,\tfrac14)$.
- Lean: el Teorema 1 general (cota de la unión sobre la ley producto en $\mathbb N^n$). Ya hay certificados de instancias concretas.
