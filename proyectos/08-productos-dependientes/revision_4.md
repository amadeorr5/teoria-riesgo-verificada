# Revisión 4 — TEOREMA.md, §6 a §8 (Teorema 6, mapa de fases, Teorema 7, Proposición 8)

Fecha: 2026-12-03. Alcance: líneas 294–449 de `TEOREMA.md`. Las secciones 1 a 5 quedaron cubiertas en `revision.md`, `revision_2.md` y `revision_3.md`.

Script: `experimentos/revision_4.py`, salida en `experimentos/revision_4_salida.txt` (75 OK y 0 fallas, unos 30 s). No importa nada de `exp15`, `exp17` ni `exp18`: el álgebra está rehecha con sympy, M₃(t) se recalcula con dos cuadraturas propias en mpmath y la EDO del Lema B se integra con scipy.

**Resumen.**
- Las pruebas del Teorema 6 y del Teorema 7 son correctas. No encontré errores de fondo.
- La forma cerrada de M₃(t) coincide con dos cuadraturas independientes a 10⁻⁴¹, en 18 valores de t. M₃(0,99) = 0,2398547335 está confirmado.
- Hay cinco observaciones menores de redacción o de rótulo: O1 a O5, al final.

---

## Teorema 6, familia (t, −t, 0) (l. 294–346)

| # | Afirmación | Línea | Veredicto |
|---|---|---|---|
| 6.1 | La ecuación del camino es $b(1-2A)-a\,p_3=\tfrac{a+b}2H(a,b)$, y $p_3=1-4B=2a-1+t(1-a^2)$ | 305–306 | **Correcto.** Identidad polinómica verificada con sympy (R1). |
| 6.2 | $H(a,a)=2(a-1)(ta+t-1)$, con raíces 1 y β | 306 | **Correcto** (R1). |
| 6.3 | $H_b=2+t(2b-a)>0$ para $b\ge0$; existe la raíz $b\ge0$ si y sólo si $H(a,0)\le0$; $H(a,0)$ vale −2 en $a=1$ y es negativa en β | 308 | **Correcto.** $H$ es cuadrática en $b$ con coeficiente $t>0$ y es creciente en $b\ge0$, así que hay exactamente una raíz no negativa cuando $H(a,0)\le0$. Como $H(a,0)$ es convexa y negativa en los dos extremos, es negativa en todo $[\beta,1]$. |
| 6.4 | $-H_a=4-4ta+tb>0$ en $[0,1]^2$ salvo en $(1,0)$ con $t=1$; por lo tanto $\phi'>0$ | 309 | **Correcto.** El único cero es $t=a=1$, $b=0$, y ese punto no está en el arco porque $\phi(1)=1$. |
| 6.5 | $\phi'(1)=(4-3t)/(t+2)$, y $\phi'(1)<1\iff t>\tfrac12$; de ahí $\phi(a)>a$ en $(\beta,1)$ | 310 | **Correcto** (R1). En $(1,1)$ valen $H_a=3t-4$ y $H_b=t+2$. Como la pendiente en $a=1$ es $<1$, $\phi>a$ cerca de 1, y como la diagonal sólo se corta en β y en 1, la desigualdad vale en todo el intervalo. |
| 6.6 | $-dA/da=f_1(b)\phi'-f_1(-a)$, con el signo de $D=f_1(b)(-H_a)-f_1(-a)H_b$ | 313 | **Correcto** (R1). El signo pasa de una forma a la otra porque $H_b>0$. |
| 6.7 | $2D=2-ta+3tb-2t^2ab+t^2(b^2-a^2)>0$ | 314–315 | **Correcto.** La identidad está verificada con sympy. La cota se escribe como suma de tres términos: $(2-2t^2ab)+(3tb-ta)+t^2(b^2-a^2)$, cada uno $\ge0$ en la región, y el único caso en que se anulan los dos primeros da $2D=2$. Control numérico: el mínimo de $2D$ en 2·10⁵ puntos con $\beta\le a\le b\le1$ es 2,03. |
| 6.8 | $P=ab\,p_3$ decrece; las masas $dA$, $dB=dC$ son $\ge0$; la masa restante $1-A-2B$ vale β en el cruce, igual en las tres coordenadas | 316–318 | **Correcto.** $p_3'=2(1-ta)\ge0$ y $F_1(\beta)-F_1(-\beta)=\beta$ (R1). En la coordenada 3, la masa de $[n_3,p_3]$ es $(p_3-n_3)/2=1-A-2B$. También comprobé que las tres patas tienen el mismo producto con $B=C$: $n_2=-p_1$ y $p_2=-n_1$ salen de $Q_2(u)=-Q_1(1-u)$. |
| 6.9 | Bloque: las inclinaciones reescaladas son $(1-t,t-1,0)$, que cumplen el Corolario 4 si $t\ge\tfrac12$, y el bloque aporta $\beta^4/4$ | 319 | **Correcto.** De las tres condiciones de tipo "$i$", sólo $i=2$ es activa: $2(1-t)\le1$. Las otras dan $2(t-1)\le1$ y $0\le1$. La densidad condicional en $[-\beta,\beta]$, reescalada, es $(1+t\beta u)/2$. |
| 6.10 | Dual: el patrón $(-,+,-)$ tiene producto $(a/b)^2P<P$; no hay otros críticos; en el borde sólo quedan las esquinas pares | 320–323 | **Correcto.** Los críticos cumplen $\psi_i(x_i)=x_1x_2x_3$ para los tres $i$. Con $\psi\ge0$ monótona a cada lado, cada nivel $p>0$ da un único $l_i$ y un único $r_i$, y la paridad tiene que ser par. Con $p=0$ sólo queda el origen, porque $\psi_i=0$ sólo en $x=0$. Por KKT en las caras $x_i=\pm1$ hace falta $x_jx_k=\pm1$, así que sólo quedan esquinas. |
| 6.11 | Esquina $(-1,1,-1)$: $\varphi_2(x)=\varphi_1(-x)+c$; $g=-2\int\varphi_1'$; las partes negativa y positiva; la comparación punto a punto | 324–329 | **Correcto.** $\varphi_2'(x)=-\varphi_1'(-x)$, porque el nivel de $x$ en la coordenada 2 es el de $-x$ en la 1. $g(-1,1,-1)-g(1,-1,-1)=-2\int\varphi_1'$, con $g(1,-1,-1)=0$ por ser el comienzo de la pata $(+,-,-)$. La cadena $\phi^{-1}(y)p_3(\phi^{-1}(y))<y\,p_3(y)<\phi(y)p_3(y)$ vale con $p_3(\beta)=\beta>0$ (R1). Control R3: $g(-1,1,-1)=2{,}4\cdot10^{-5}$, 0,0149, 0,122, 0,301, 0,430 y 0,445 para $t=0{,}51$; 0,6; 0,75; 0,9; 0,99; 1. Coinciden con el 0,122 de `exp15` y el 0,430 de §5.2. |
| 6.12 | La fórmula integral del enunciado: $dS/d(-a)=f_1(\phi)\phi'+f_1(-a)$ | 298 | **Correcto.** $S=A+2B$, así que $dS/d(-a)=(f_1(b)\phi'-f_1(-a))+2f_1(-a)$. |
| 6.13 | La parametrización racional $a(m)$, $b(m)$ por la pendiente desde $(1,1)$: $m=1$ da el cruce y $m=(4-3t)/(t+2)$ da $(1,1)$ | 332–334 | **Correcto** (R1). Los puntos están sobre la elipse y sobre la recta, y los dos extremos coinciden. |
| 6.14 | La prueba no usa nada numérico; el rótulo es [D] | 305, 294 | **Correcto.** Todo lo que usa se reduce a identidades polinómicas y desigualdades elementales. |

### Forma cerrada de M₃(t) (l. 335–340)

Re-derivación independiente (R2), sin la primitiva de sympy:
- **Vía (a):** cuadratura en mpmath con 40 dígitos de la integral en $a$ del enunciado, con $\phi$ como raíz explícita de la cuadrática en $b$ y $\phi'=-H_a/H_b$.
- **Vía (m):** cuadratura en la pendiente $m$, con $dS=-f_1(b)\,db-f_1(-a)\,da$.

Resultados:
- **Forma cerrada contra la vía (a):** diferencia ≤ 1,2·10⁻⁴¹ en 18 valores de t. Son 0,5; 0,51; 0,523; 0,55; 0,6; 0,65; 0,6789; 0,7; 0,75; 0,8; 0,8123; 0,85; 0,9; 0,9371; 0,95; 0,99; 0,999 y 1.
- **Vía (m):** coincide con las otras dos en t = 0,6 y en t = 0,99.
- **M₃(0,99) = 0,23985473349770893138…** Redondeado a 10 cifras da **0,2398547335**: confirmado.
- **t = 1:** $\tfrac{1937}{5145}-\tfrac{256\sqrt7}{2401}\arctan\tfrac{\sqrt7}{5}=0{,}2391873538405\ldots$, igual a la cuadratura: confirmado.
- **t = ½:** da ¼ exacto: confirmado.
- **Tabla de la l. 303** (0,2499752; 0,2489918; 0,2447431; 0,2398547; 0,2391874): confirmada.
- **Déficit en t = 0,55** (l. 346): $\tfrac14-M_3=1{,}094\cdot10^{-6}$, confirmado.
- **Control cruzado con la EDO general del §8 (R6):** θ = (−0,95; −0,95; 0) es la familia del Teorema 6 en el marco normalizado, con t = 0,95. La EDO da 0,2422704513 y la forma cerrada 0,2422704523: la diferencia es error de cuadratura de la salida densa.

**Veredicto sobre la forma cerrada.** El rótulo de la l. 340 es el adecuado: [D] módulo la integración simbólica, respaldado por [N] a 40 dígitos. La concordancia en 18 puntos no prueba la identidad, aunque las dos funciones sean analíticas en t. No verifiqué la combinación de los dos arcotangentes (l. 339) por separado; queda cubierta por la concordancia numérica.
- **Para pasar a [D] pleno:** obtener la primitiva en $m$, que es racional más arctan, comprobar que su derivada es el integrando (una identidad racional) y evaluarla en los extremos.
- Lo intenté con sympy (`integrate` del integrando racional con t simbólico) y no terminó en 3 minutos. Conviene guardar la primitiva que produjo `exp15` y verificarla derivando.

---

## §7, mapa de fases (l. 348–391)

| # | Afirmación | Línea | Veredicto |
|---|---|---|---|
| 7.1 | Las cuatro desigualdades del Corolario 4 son $\varepsilon\cdot\theta\ge-1$ para los cuatro ε | 351 | **Correcto.** |
| 7.2 | A lo sumo una falla; cambiando dos signos se puede suponer $\varepsilon=(1,1,1)$ | 352 | **Correcto.** La suma de dos ε distintos es siempre $\pm2e_i$ (R4), así que dos fallas darían $\pm2\theta_i<-2$. Además, $\varepsilon\cdot\theta=(1,1,1)\cdot(\varepsilon\circ\theta)$, y cambiar el signo de $X_j$ cambia $\theta_j$ por $-\theta_j$ sin cambiar el producto. |
| 7.3 | $(t,-t,0)\to(-t,-t,0)$ cambiando $X_1$ y $X_3$, con $\sigma=-2t$ | 353 | **Correcto.** El mínimo sobre ε es $-2t$, con ε = (−1, 1, −1). |
| 7.4 | Bonferroni: $P(X_1,X_2,X_3<0)\ge(-\sigma-2)/4>0$ en todo acoplamiento si $\sigma<-2$ | 365–367 | **Correcto.** $F_i(0)=\tfrac12-\tfrac{\theta_i}4$, y $P(\cap A_i)\ge\sum P(A_i)-2$. Con los tres negativos estrictos el producto es $<0$, así que ningún plan tiene producto $\ge0$ casi seguro. |
| 7.5 | Si $\sigma\ge-2$ hay un acoplamiento con producto $\ge0$ casi seguro: Teorema 1 con $q_i=F_i(0)$, y $S=\{1,2,3\}\iff\sigma\ge-2$, $S=\{i\}\iff\theta_j+\theta_k-\theta_i\le2$ | 368–369 | **Correcto, con un matiz de redacción (O1).** Las dos equivalencias están verificadas con sympy (R4). La construcción es válida: primero los signos con paridad par, después cada $X_i$ dado su signo, con cualquier acoplamiento condicional. El matiz es que "siempre vale" no es cierto para θ arbitraria: θ = (−1, 1, 1) da $\theta_2+\theta_3-\theta_1=3$. Vale en el marco normalizado ($\le1$), o porque σ es el mínimo sobre ε: la condición es $\varepsilon\cdot\theta\ge-2$, que se sigue de $\sigma\ge-2$. |
| 7.6 | $F_i(-\beta)+F_j(\beta)+F_k(\beta)=\tfrac32+\tfrac\beta2-\tfrac{(1-\beta^2)\sigma}4$, simétrico en $i$; $=2\iff(1-\beta)(1+(1+\beta)\sigma/2)=0$; $\beta=2/\lvert\sigma\rvert-1$ | 370–372 | **Correcto** (R4, para los tres $i$). Los casos particulares $\tfrac2{3\lvert\theta\rvert}-1$ y $(1-t)/t$ también son correctos. |
| 7.7 | El bloque admite el Corolario 4: $\sigma\beta=\lvert\sigma\rvert-2\ge-1$, y las otras tres sumas son $\ge-\beta\ge-1$ | 373 | **Correcto** (R4). La segunda parte usa que en el marco normalizado las otras tres $\varepsilon\cdot\theta$ son $\ge-1$. |
| 7.8 | Tabla de fases: la fila de la fase 2 dice "$-2\le\sigma<-1$" y le asigna [D] por el Teorema 7 | 360 | **Observación O2.** El Teorema 7 está enunciado con $-2<\sigma$ (l. 413), y su paso 2 usa $\sigma>-2$ (l. 422–423). En σ = −2 (β = 0) el [D] sale del Teorema 6 con t = 1 o por continuidad, pero no del Teorema 7. Conviene decirlo en la tabla. |

---

## §8, Teorema 7 y Proposición 8 (l. 391–449)

### Marco (l. 392–394)
- **$\theta_i+\theta_k<0$ para todo par:** correcto. Sale de sumar $\sigma<-1$ con $\theta_i+\theta_k-\theta_j\le1$, y por lo tanto a lo sumo una $\theta_i$ es positiva.
- **El borde $|\theta_i|=1$ por continuidad:** razonable, con un matiz. Hace falta $|\theta_i|<1$ de verdad: con $\theta_i=-1$ vale $\gamma_i=f_i(1)=0$ en $S=0$, y la EDO es singular en el arranque, con $m_i(0)=0$. R6 lo confirma: con −0,99999 el mínimo de $m_1$ es ≈ 0.
- La continuidad de $M_3$ en las marginales es estándar: costo continuo y acotado, soporte compacto.

### Lema A (l. 396–400) — **correcto, con una errata (O3) y un choque de notación (O4)**
- **Correcto (R5):** $F_i(r_i)-F_i(l_i)=\tfrac{1+\rho}2a_i-\tfrac{\theta_i(1-\rho^2)}4a_i^2$, $\alpha_ia_i=\kappa-D_i$ y $\gamma_ir_i=\rho(\kappa+D_i)$.
- **Monotonía de $u_i=D_i/\kappa$ en $\theta_i$** a $(\rho,\kappa)$ fijos: correcta. Lo probé así:
  - $u=\tfrac{1+\rho}{1-\rho}\bigl(\tfrac a{2\kappa}-1\bigr)$, creciente en $a$;
  - $\partial\kappa/\partial a=\tfrac12-\theta(1-\rho)a/2>0$ y $\partial\kappa/\partial\theta<0$, así que $da/d\theta>0$;
  - con $\rho=1$, $u=2\kappa\theta$.
  - $\rho$ y $\kappa$ son comunes a las tres coordenadas en cada $S$, así que ordenar las $u_i$ es ordenar las $\theta_i$.
- **O3:** "La masa que queda **fuera** de $[l_i,r_i]$" debe decir **dentro**. La masa dentro es $K=1-S$; la de afuera es $S$, que se reparte en $M_i$ arriba y $M_j+M_k$ abajo.
- **O4:** $u_i$ se usa con dos sentidos: $u_i=F_i(l_i)$ en la l. 394 y $u_i=D_i/\kappa$ en la l. 400 y siguientes. Conviene renombrar uno de los dos.

### Lema B (l. 402–411) — **correcto**
- **El sistema.** Lo resolví con sympy (R5): 7 incógnitas, que son $a_i'$, $\rho'$ y $m_i$, y 7 ecuaciones, que son $-\alpha_ia_i'+m_i=1$, $m_i=-\gamma_i(\rho a_i)'$ y $\sum m_i=1$. Tiene solución única, y coincide exactamente con $m_i$, $\mu$, $a_i'$ y $(\log\rho)'$ de la l. 403.
- **$m_i<1$:** correcto. Equivale a $\mu<x_{\min}$, que es la suma de la l. 405, y cada término $(x_i-x_{\min})/(x_i+y_i)<1$ porque $x_{\min},y_i>0$ con $\rho>0$.
- **$m_j>0\iff C_j$:** correcto. La equivalencia es $\sum_i(x_i+y_j)h_i>2$, donde el término $i=j$ vale 1.
- **$f(u;v)=(x_i+y_j)/(x_i+y_i)$, en sus dos formas:** verificado con sympy. El factor $1/\kappa$ común se cancela.
- **$f\ge1$ si $u\le v$:** correcto. Hace falta $\lvert u\rvert<1$, que vale porque $\kappa(1-u)=\alpha a>0$ y $\rho\kappa(1+u)=\gamma r>0$. Si $u_j$ no es el mínimo estricto, $C_j$ vale porque el otro término es $>0$.
- **$1-f<\tfrac14$ si $u_i\le0$:** correcto. $(u_i-u_j)/(1-u_j)$ crece en $u_i$, así que es $\le-u_j/(1-u_j)<\tfrac12$. Además $(1+u)/(1+\rho-(1-\rho)u)$ crece en $u$ (su derivada tiene numerador 2), así que es $\le1/(1+\rho)$. El máximo muestreado es 0,2427.
- **$\mu>0$ en $S=0$:** correcto. $\sum x_ih_i=\tfrac32-\tfrac\sigma2$ (sympy), así que ρ empieza bajando exactamente fuera de la región ¼.
- **"$P=\rho\prod a_i$ decrece si $m_i\in(0,1)$"** (l. 411): correcto, pero falta el porqué (O5). ρ **no** es monótono: vuelve a 1. El argumento es que $r_i'=-m_i/\gamma_i<0$ (lo verifiqué con sympy), así que $P=r_ia_ja_k$ es producto de tres factores positivos decrecientes. Conviene escribir esa línea, porque es lo que da la monotonía de $\psi_i$ a los dos lados en el paso 3.

### Teorema 7 (l. 413–436)

| # | Afirmación | Línea | Veredicto |
|---|---|---|---|
| T7.1 | $C$ en las subfamilias: "todas ≤ 0" y "dos iguales" | 418–420 | **Correcto.** Con dos iguales, el par igual es negativo por la observación de los pares. Si la tercera es menor, todas son $\le0$. Si es mayor o igual, el mínimo no es estricto o es el par empatado, y entonces $f(u_k;u_i)=1$. |
| T7.2 | ρ → 0 es imposible ($K>0$ por el Lema A, $K=-\tfrac12-\tfrac\sigma4<0$ por las masas) | 422 | **Correcto.** |
| T7.3 | $a_i\to0$ es imposible | 423 | **Correcto.** Un detalle implícito: si $K=0$, para $j\ne i$ la otra raíz $a_j=2/(\theta_j(1-\rho))$ es negativa o $>1$, así que todos los $a_j\to0$. |
| T7.4 | ρ → 1 da $a_i=K$ y $K\in\{1,\beta\}$; como $S>0$, es el cruce | 424 | **Correcto.** Con ρ = 1, las ecuaciones individuales $F_i(K)-F_i(-K)=K$ se cumplen solas; la única condición es $\sum M_i=1-K$, que es $(K-1)(1+\sigma(K+1)/2)=0$. $K=1-S$ es estrictamente decreciente, así que no se puede volver a $K=1$. |
| T7.5 | Argumento global: con $S<1$ y prolongación por la función implícita, el camino llega al cruce | 426 | **Correcto, en forma de esbozo.** Lo que falta escribir: <br>(i) $K>0$ en el dominio, porque $K=\tfrac{1+\rho}2a(1-\theta(1-\rho)a/2)$, así que $S<1$ y el intervalo maximal es finito; <br>(ii) los $a_i$ son monótonos, así que tienen límite, y ρ queda determinado por $(a_1,K)$ por el Lema A, así que también tiene límite; <br>(iii) el jacobiano del sistema es invertible si y sólo si $\sum h_i>0$, que siempre vale. <br>Con eso el límite es interior (y se prolonga) o es uno de los tres bordes. Numéricamente (R6), 8 casos, 3 de ellos con una θ positiva y dos iguales, llegan al cruce con $S=1-\beta$ a 10⁻¹⁰, con $m\in(0,1)$, y con $a_i$, $r_i$ y $P$ estrictamente decrecientes. |
| T7.6 | Dual: $(r,r,r)$ tiene producto $\rho^2P<P$; los impares son negativos; el bloque vale por AM-GM y el Corolario 4 reescalado | 427–431 | **Correcto.** Los patrones pares son $(r,r,r)$ y los tres $(r_i,l_j,l_k)$, que son exactamente las patas. |
| T7.7 | Esquina $(1,1,1)$: $I_i=-\int\prod a\,d\rho$, igual para los tres $i$; integración por partes $I=(1-\beta^3)+\int\rho\,d\Pi>0$ | 432–434 | **Correcto.** La parte negativa es $\int\rho a_ja_k\,da_i$, la positiva es $-\int a_ja_k\,dr_i$, y con $dr_i=\rho\,da_i+a_i\,d\rho$ queda $I_i=-\int\Pi\,d\rho$. Por partes: $[\Pi\rho]$ va de $1$ a $\beta^3$, y $\rho\,d\Pi\ge d\Pi$ porque $d\Pi<0$ y $\rho\le1$, con desigualdad estricta en el interior. R6: $I$ directo e $I$ por partes coinciden a 5 decimales en los 8 casos; por ejemplo $I=0{,}17486$ con θ = (−1; −0,6; −0,3). |
| T7.8 | Valores | 436 | **Confirmado.** <br>• θ = (−0,99999; −0,6; −0,3): $M_3=0{,}24267908$, contra 0,242679 de `exp17`. <br>• θ = (−0,5; −0,5; −0,5): 0,2490617997, contra 0,2490618 del régimen B. <br>• θ = (−0,95; −0,95; 0): coincide con el Teorema 6, ver arriba. |

**Veredicto del Teorema 7.** Correcto como [D] en las dos subfamilias y como [D módulo C] en general, con el rótulo de la l. 413. Lo único que conviene agregar es T7.5 (i)–(iii) y O5.

### Proposición 8 (l. 438–449): qué es [D] y qué es [N]
- **[D], correcto:**
  - Con σ < −2 y en las subfamilias, el camino tiene $m_i\in(0,1)$ para $\rho\in(0,1]$. El Lema B y la condición $C$ sólo usan $\rho\in(0,1]$.
  - No vuelve a ρ = 1, porque el cruce exigiría $K=\beta<0$, y $K=1$ es imposible porque $S>0$.
  - $a_i\to0$ es imposible, porque el argumento sólo necesita $\sigma\ne-2$.
  - Por lo tanto llega a ρ = 0 con $a_i>0$ y $K=-\tfrac12-\tfrac\sigma4>0$.
  - Además, la EDO es regular al llegar a ρ = 0. Con $h_i\sim\gamma_ir_i\propto\rho$, $\mu\sim1/(c\rho)$, así que $\rho'=-\mu\rho$ tiende a un límite finito y $m_i$ también.
  - R6, 4 casos: ρ llega a 10⁻⁷ con $K$ igual a $-\tfrac12-\tfrac\sigma4$ a 10⁻⁵, $a_i>0$ y $m\in(0,1)$.
- **[N]:**
  - el tramo con ρ < 0, es decir el signo de $m_i$ ahí, donde $x_i<0$;
  - la existencia y unicidad de $\rho_T\in(-1,0)$;
  - la monotonía de la densidad de $\log|X_i|$ en el bloque y la condición de medias de Wang–Wang;
  - el dual completo de la fase 3.

  Todo eso sale de `exp18` (5) y está bien rotulado en las l. 453–459. La l. 459 identifica bien lo que falta.
- **La frase "Es el tramo de $P>0$ de la estructura 5.1" (l. 442):** correcta como descripción. La optimalidad de la estructura completa sigue siendo [C, N], como dice el título.

---

## Observaciones (todas menores, ninguna cambia un resultado)
- **O1 (l. 368):** "que siempre vale" debe decir "que vale en el marco normalizado, donde $\theta_j+\theta_k-\theta_i\le1$". Contraejemplo fuera del marco: θ = (−1, 1, 1).
- **O2 (l. 360 contra l. 413):** la tabla pone la fase 2 con −2 ≤ σ y la marca [D] por el Teorema 7, pero el Teorema 7 pide σ > −2. Hay que aclarar cómo se cubre σ = −2: por el Teorema 6 con t = 1 en esa familia, o por continuidad.
- **O3 (l. 396):** donde dice "fuera de" debe decir "dentro de" $[l_i,r_i]$.
- **O4 (l. 394 contra l. 400):** $u_i$ tiene dos definiciones.
- **O5 (l. 411):** agregar "porque $r_i'=-m_i/\gamma_i<0$, $a_i'<0$ y $P=r_ia_ja_k$". Sin esa frase el lector puede pensar que se usa la monotonía de ρ, que es falsa.
- **Sugerencia (l. 340):** guardar la primitiva en $m$ de `exp15` y verificarla derivando, para pasar la forma cerrada a [D] sin depender de `integrate`.
- **Sugerencia (l. 426):** escribir T7.5 (i)–(iii).
