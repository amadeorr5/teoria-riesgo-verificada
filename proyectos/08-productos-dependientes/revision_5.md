# Revisión 5 — Proyecto 08: correcciones de la revisión 4, forma cerrada, Lema C (§9) y Teorema 9 (§10)

Fecha: 2026-12-03. Revisión del trabajo de Amadeo Rodríguez Ribas (ORCID 0009-0006-9363-9605), sobre `TEOREMA.md` en el estado del commit f7b5e25. Las líneas citadas son las de ese archivo.

Script propio: `experimentos/revision_5.py`, con salida en `experimentos/revision_5_salida.txt` ("RESULTADO: TODO OK"). El script no importa `exp15b`, `exp19` ni `exp20`; de `exp15b_primitiva.txt` sólo lee la primitiva, para verificarla.

## Resumen

- **Correcciones de la revisión 4.** Las siete están bien hechas: O1–O5, el argumento global y la nota de σ = −2.
- **Forma cerrada del Teorema 6.** Pasa a **[D] correcto**. Verifiqué $G'$ contra mi propio integrando, la combinación de arcotangentes y la evaluación en los extremos.
- **Lema C (§9).** **Correcto como [D]**. Rehíce el certificado por intervalos con código propio y repasé a mano toda el álgebra.
  - Hay un dato numérico equivocado en la l. 475: el supremo sin la cota de w es ≈ 1,0197 y no 1,0066.
  - Hay una justificación que falta en la l. 461: de dónde sale $\theta_k<-\theta_i$.
- **Teorema 9 (§10).** **Correcto como [D]**. Intenté romperlo y no pude:
  - 43 θ al azar con σ < −2, con EDO propia que cruza ρ = 0;
  - dual completo en 8 casos;
  - LP multimarginal en 6 casos.

  Todos los certificados se reproducen con código independiente.
- **Quedan rótulos viejos que ya contradicen §9–§10.** Están en las l. 360–361, 415–421 y 445–456; ver R1–R3 al final.

## 1. Correcciones de la revisión 4

| Ítem | Líneas | Veredicto |
|---|---|---|
| O1: "vale en el marco normalizado, donde $\theta_j+\theta_k-\theta_i\le1$", con el contraejemplo (−1, 1, 1) | 370 | **Correcto.** |
| O2: nota sobre σ = −2 | 363 | **Correcto.** [D] sólo en (−1,−1,0), por el Teorema 6 con t = 1; el valor sale por continuidad. La continuidad de $M_3$ en θ está bien argumentada: las marginales convergen débilmente, y $x_1x_2x_3$ es continua y acotada en $[-1,1]^3$, así que el sup sobre acoplamientos es continuo (compacidad de los acoplamientos y estabilidad del transporte óptimo). La estructura queda [C]: es el rótulo justo. |
| O3: "dentro de $[l_i,r_i]$" | 398 | **Correcto.** |
| O4: $L_i=F_i(l_i)$ en lugar del viejo $u_i$ | 396 | **Correcto.** $u_i$ queda sólo como $D_i/\kappa$. |
| O5: $P$ decrece por $r_i'=-m_i/\gamma_i$, sin usar ρ monótono | 413 | **Correcto.** |
| Argumento global (i)–(iii) | 428–432 | **Correcto.** (i) $\kappa>0$ porque $w\theta_ia_i<2$. (ii) Hay límites por monotonía, y ρ queda determinado por el Lema A. (iii) El sistema es invertible si $\sum h>0$. Es lo que pedía T7.5. |
| Proposición 8: rango de $\rho_T$ corregido a $[-0{,}1442;-0{,}1169]$ | 452 | **Correcto como dato de esos 60 casos.** En mis 43 casos el rango es $[-0{,}1491;\,-0{,}1166]$: el extremo inferior baja un poco, y el superior queda pegado a la cota $-0{,}1165$ del Teorema 9. Las dos cosas son compatibles con el enunciado. |

## 2. Forma cerrada del Teorema 6 (l. 335–340) — **[D] correcto**

| Afirmación | Veredicto y evidencia |
|---|---|
| $G'=R$ para la primitiva guardada | **Correcto.** Lo verifiqué contra **mi** integrando: $-P\,dS/dm$ con $dS=-f_1(b)\,db-f_1(-a)\,da$, la orientación de la revisión 4, sin usar la $R$ de `exp15b`. La diferencia $G'(m)+P\,dS/dm$ evaluada en 25 puntos racionales $(t,m)$ da 0 a 80 dígitos. Se complementa con la identidad racional exacta de `exp15b` (2). |
| Combinación de arcotangentes | **Correcto.** Verifiqué con sympy $\tan(x-y)=-\sqrt7(2t-1)/5$ y $1+xy=20/(7(t+2))>0$, así que $x-y\in(-\pi/2,\pi/2)$ y la resta es un solo arcotangente. |
| $G(m_0)-G(1)+\beta^4/4$ igual a la forma cerrada | **Correcto.** Coincide a 30 dígitos en t = 0,6, 0,75, 0,99 y 1; en t = 1 da 0,2391873538…, como la l. 338. |
| Redacción | **Observación R4.** La l. 339 todavía dice "$\tan(x+y)=\sqrt7(2t-1)/5$ y $1-\tan x\tan y>0$", mientras que la l. 340 y el código usan la resta con $1+xy>0$. Es lo mismo con $y\to-y$, pero conviene dejar una sola versión. El docstring de `exp15b` también dice "por tan(x+y)". |

## 3. Lema C (§9, l. 458–476) — **[D] correcto**

| Paso | Líneas | Veredicto y evidencia |
|---|---|---|
| Reducción: sólo falta una $\theta_i>0$ con $\theta_j$ mínimo estricto, y $\theta_k<-\theta_i<0$ | 461 | **Correcto, falta una línea (R5).** El orden de las $u$ es el de las τ, y el de las τ es el de las θ, porque $\theta_l=g(\tau_l)/(4\kappa)$ con $g$ creciente y κ común. Así que "u mínimo estricto" equivale a "θ mínimo estricto". La desigualdad $\theta_i+\theta_k<0$ sale del marco: $(-1,1,-1)\cdot\theta\ge-1$ da $\theta_i+\theta_k\le(\sigma+1)/2<0$. Hay que escribirlo. De ahí sale también que hay a lo sumo una θ positiva. |
| 1. $u_l=(2-w)\tau_l/(2-w\tau_l)$ y $1-f=\mathrm{def}$ | 462–464 | **Correcto.** Verifiqué con sympy $4\kappa=a(2-w\tau)$, $u=D/\kappa$ y $1-f(u;v)=\mathrm{def}(\tau;\tau_v)$. |
| Monotonías de def en τ y en $s=-\tau_v$ | 464 | **Correcto.** En s es inmediato: $(\tau+s)/(1+s)$ tiene derivada $(1-\tau)/(1+s)^2>0$. En τ lo comprobé muestreando $\partial_\tau\mathrm{def}>0$ en 2·10⁵ puntos con $w\in[0,1]$ y $-1\le\tau_v<\tau<1$. El texto no da prueba para τ. Es una propiedad elemental (numerador creciente, denominador decreciente y positivo), pero conviene escribir esa frase. |
| 2. Restricción de pares $\tau_k<-x^*$ | 465 | **Correcto.** $g(\tau)=\tau(2-w\tau)$ es creciente para $\tau<1/w$, y $x^*$ resuelve $2x+wx^2=2t-wt^2$ (sympy). |
| 3. Peor caso $\tau_j=-1$ | 466–467 | **Correcto.** $\tau_j=\theta_ja_j\ge-1$, y def es creciente en s para los dos sumandos. |
| 4. Cota de w | 468–469 | **Correcto.** $S=\sum(1-F_l(r_l))\ge\sum(1-F_l(\rho))$ porque $r_l=\rho a_l\le\rho$. La identidad $\sum(1-F_l(\rho))=w(3/2+\sigma(2-w)/4)$ está verificada con sympy, y es $\ge w(1+w)/2$ si $\sigma\ge-2$. Además $|\sigma|\le2-\theta_i$ da $1-\beta\le2(1-\theta_i)/(2-\theta_i)$ (sympy). El texto pasa de $w(1+w)\le\dots$ a $w\le\dots$, que es válido pero pierde el factor $(1+w)$. Por último $t=\theta_ia_i\le\theta_i$, y $4(1-\theta)/(2-\theta)$ es decreciente. En 40 caminos de fase 2 con una θ > 0, con EDO propia, se cumple $w\le4(1-\theta_i)/(2-\theta_i)$ en todo el camino. |
| 5. Certificado | 470–473 | **Correcto, reproducido.** Con mis propios intervalos (mpmath `iv`, otra estrategia de bisección), (A) $\Phi\le0{,}7$ en $[0,\tfrac12]\times[0,1]$ cierra en 74 cajas y (B) $\partial_w\Phi\le0{,}1$ en la región cierra en 1984 cajas. El álgebra final está verificada: $\Phi(0,t)=(1+t^2)/2$ (sympy), $4/(2-t)\le4$ y $(1+t)/2\ge3/4$ en $[\tfrac12,1)$. **Cerca de t → 1** el margen real $(1-\Phi)/(1-t)$, minimizado sobre w en la región, vale 0,95, 0,957, 0,994 y 0,9994 en t = 0,9, 0,99, 0,999 y 0,9999: está muy por encima del 0,35 que usa la prueba. La cota es holgada, no apretada. |
| Caminos reales | — | En 40 θ al azar en fase 2, con una θ > 0 y mínimo estricto, el camino llega al cruce $S=1-\beta$ con $m\in(0,1)$; el mínimo de m es 0,0038. |
| "Por qué hizo falta la cota de w": supremo ≈ 1,0066 en w ≈ 0,46 | 475 | **Dato equivocado (R6).** El supremo de Φ en $[0,1)\times[0,1]$ es **≈ 1,0197**, en el límite t → 1 con **w ≈ 0,542**. Por ejemplo, $\max_w\Phi(w;0{,}999)=1{,}0174$. El 1,0066 se parece al valor en t ≈ 0,995. La conclusión cualitativa (sin la cota la desigualdad falla) se mantiene. |

**Veredicto del Lema C:** correcto como [D]. El Teorema 7 vale en toda la fase 2.

## 4. Teorema 9 (§10, l. 477–500) — **[D] correcto**

| Afirmación | Líneas | Veredicto y evidencia |
|---|---|---|
| 1. Todas las $\theta_l<0$ | 483 | **Correcto.** |
| 2. En ρ = 0, $K=(\lvert\sigma\rvert-2)/4$ y $a_l\le(\lvert\sigma\rvert-2)/2\le\tfrac12$ | 484 | **Correcto.** En ρ = 0, $S=\sum(1-F_l(0))=\tfrac32+\tfrac\sigma4$, y $K=\tfrac{a_l}2(1+\tfrac{\lvert\theta_l\rvert a_l}2)\ge a_l/2$. Se usa la Proposición 8, que pide "todas ≤ 0", y eso vale por el paso 1. En los 43 caminos se cumple $a_l(0)\le(\lvert\sigma\rvert-2)/2$. |
| 3. $u_l\in[-(1+\rho)/4,0]$ | 485 | **Correcto.** u es creciente en τ, $\tau\ge-\tfrac12$, y en $\tau=-\tfrac12$ vale $u=-(1+\rho)/(4+w)$. En los caminos, $u\in[-\tfrac14,0]$ en todo el tramo ρ < 0. |
| Fórmula de $m_i$ en (u, ρ) y $\kappa\rho\mu=(\sum p-2)/\sum e$ | 486–487 | **Correcto.** La comparé contra **mi** sistema lineal 7×7, con incógnitas $a_l'$, ρ′ y $m_l$, armado desde $m_l-\alpha_la_l'=1$, $m_l+\gamma_l(\rho'a_l+\rho a_l')=0$ y $\sum m=1$. Usé 2000 puntos con ρ ∈ (−0,9; 0] y κ al azar, y el error máximo fue 1,3·10⁻¹³. La fórmula no depende de κ y es finita en ρ = 0. |
| Certificado de `exp20` (a): $0<m_i<1$, $\sum p>2$ y $\lvert P\rvert$ creciente en la caja | 488–491 | **Correcto, reproducido.** Lo hice con intervalos propios, **para los tres i sin usar la simetría**: cierra en 5338 cajas. La condición de $\lvert P\rvert$ creciente es $(\log\lvert P\rvert)'>0$ con $P=r_ia_ja_k$. Usa $a'/a$ y $r'/r$, que con las fórmulas del Lema B y $Y=\kappa(1-u)$, $X=\rho\kappa(1+u)$ da exactamente la expresión del texto. |
| K > 0 hasta ρ = −1/5 | 492 | **Correcto, con una precisión (R7).** La acotación de $d\log K/d\rho$ sale de que el certificado da una cota inferior positiva de $\sum p-2$ en cada una de las finitas cajas. Así que $\sum p-2\ge c>0$ en toda la caja, y $\sum e$ es continua en la caja compacta (con $q_l\ge1+\rho\ge\tfrac45$), así que está acotada. Conviene decirlo así ("el mínimo de las cotas inferiores es positivo"), porque "acotada en la caja" no figura en la salida de `exp20`. La prolongación es un argumento de continuación estándar: mientras el camino esté en la caja, valen las desigualdades. |
| 4. $E\ge E_0$, $E_0$ decreciente y $E_0(0{,}1165)>0$ | 493–494 | **Correcto.** $E_0(0{,}1165)=3{,}2\cdot10^{-4}>0$ (mpmath), y $E_0'<0$ (muestreo propio; `exp20` lo hace por intervalos). $E\ge E_0$ porque la densidad $1+c_lw$ es una inclinación creciente. |
| $E\le E_0+3\cdot\tfrac12\mathrm{Cov}$ en $\lambda_0=1/5$: $-0{,}1835+0{,}1482<0$ | 495 | **Correcto.** Verifiqué la identidad de inclinación $E_c[\log W]-E_u[\log W]=c\,\mathrm{Cov}_u/(1+cE_uW)$ por cuadratura a 25 dígitos, y $c_l\le\tfrac12$ por el paso 2. |
| La primera raíz alcanza, sin unicidad | 496 | **Correcto.** El plan construido (patas hasta la primera raíz y bloque ahí) es factible. El dual sólo usa propiedades del tramo $[\rho_T,1]$: monotonías, continuidad en la juntura ($P(\rho_T)=-\kappa_b$) y $\rho_T>-1$. Lo que pase con E más allá de $\rho_T$ es irrelevante. En los 43 caminos, $\rho_T\in[-0{,}1491;\,-0{,}1166]\subset(-\tfrac15,-0{,}1165)$. |
| 5. Wang–Wang con θ distintas | 497 | **Correcto.** $V_l=\log W_l$ tiene densidad $\propto(1+c_le^v)e^v$, **creciente** en $[\log\lambda_0,0]$, y las tres longitudes son iguales a $-\log\lambda_0$. Reflejando, $-V_l$ tiene densidad decreciente en $[0,L]$. La condición de media de Wang–Wang (2016, Teorema 3.2) para densidades monótonas es $\sum E[-V_l]\ge\max L=L$, que equivale a $E\le0$. El centro requerido, $\sum(-V_l)=-\log\lambda_0$, es exactamente el caso de igualdad, $E=0$. Las masas iguales salen del Lema A. No volví a cotejar el enunciado exacto del paper en esta ronda; uso la forma no estricta de la condición, que es la del teorema según lo revisado en rondas anteriores. |
| 6. Dual y clasificación | 498 | **Correcto, verificado numéricamente.** Armé el dual completo con código propio en 8 θ al azar: $\varphi'=P/x$ en las patas izquierdas, $a_ja_k$ en las derechas (regular en ρ = 0) y $-\kappa_b/x$ en el bloque. En la grilla $41^3$ más 60 búsquedas locales (L-BFGS-B), $\min g\ge-2{,}5\cdot10^{-12}$, con $g=0$ en los comienzos de las tres patas. No hay puntos críticos espurios para ρ < 0. Lo que usa la clasificación (P estrictamente monótono, $l$ y $r$ monótonos, $\rho_T>-1$) está en los pasos 2–3 y en el certificado. |
| 7. Esquina: $I=\int_{\rho_T}^1\Pi\,d\rho+\kappa_b\log(1/\lvert\rho_T\rvert)>0$ | 499–500 | **Correcto.** Los dos términos son positivos. En los 8 casos del dual, $g(1,1,1)=2I$ coincide con la integración directa de φ′. En el ejemplo 5.1, mi $I=0{,}5420923$ (trapecios) contra 0,5420947. |
| Valor $M_3=\int P\,dS-\kappa_bK_T$ | 480 | **Correcto.** En el ejemplo 5.1 da 0,184533482, frente a 0,18453348324721 de la revisión 3. |

**Intento de romper el Teorema 9.**
- **Caminos.** Probé 43 θ con σ < −2: 38 al azar en $(-1,0)^3$, más (−0,99, −0,98, −0,97), (−0,9, −0,9, −0,9), (−0,999, −0,999, −0,0025) (pegado a σ = −2), (−0,7, −0,7, −0,62) y (−0,98, −0,52, −0,51). Para cada uno integré la EDO propia en (u, ρ), que es regular en ρ = 0, con DOP853 y tolerancias 10⁻¹¹/10⁻¹³, y localicé la primera raíz de E con brentq. En **todos**:
  - $m\in(0,1)$;
  - $a$, $r$ y $P$ son estrictamente monótonos;
  - ρ es monótono en el tramo ρ < 0;
  - $u\in[-\tfrac14,0]$;
  - $I>0$;
  - $\rho_T$ está en la caja.
- **LP multimarginal.** Lo hice con código propio en 6 casos: n = 16, 24 y 32 átomos por marginal, en las medias condicionales, extrapolando en $1/n^2$. Las diferencias con la estructura son 2·10⁻⁵, 3·10⁻⁵, 2·10⁻⁵, 1·10⁻⁵, 3·10⁻⁵ y 1,5·10⁻⁴, y el LP queda siempre por debajo de la estructura con n = 32.
- **Conclusión.** No encontré contraejemplo. El margen más chico está en la cota superior de $\rho_T$: −0,1166 contra −0,1165, cerca de σ → −2. No es un riesgo para la prueba, porque la cota es analítica y certificada, pero indica que el 0,1165 no se puede mejorar mucho.

## 5. Observaciones (redacción y rótulos)

- **R1 (l. 360–361, tabla de fases).** La fila de la fase 2 todavía dice "[D módulo la condición C, N] en el resto", y la de la fase 3 dice "[C, N] el resto". Con el Lema C y el Teorema 9 las dos pasan a [D]. La tabla de la l. 503 ya lo dice, así que el documento se contradice.
- **R2 (l. 415–421, Teorema 7).** El rótulo "[D módulo C] en general" y la frase "pero no está probado" quedaron viejos. Conviene remitir al Lema C.
- **R3 (l. 445 y 456, Proposición 8).** "Estructura completa [C, N]" y "Falta para [D]: el signo de $m_i$ con ρ < 0 … la ubicación de $\rho_T$" ya están resueltos por el Teorema 9. Conviene dejar una nota que remita a §10.
- **R4 (l. 339).** Unificar la versión $\tan(x+y)$ con la $\tan(x-y)$ de la l. 340 (y en el docstring de `exp15b`).
- **R5 (l. 461).** Justificar $\theta_k<-\theta_i$ con el marco: $\theta_i+\theta_k\le(\sigma+1)/2<0$. Agregar una frase para la monotonía de def en τ (l. 464).
- **R6 (l. 475).** El supremo es ≈ 1,0197 (w ≈ 0,542, t → 1), no 1,0066 (w ≈ 0,46).
- **R7 (l. 492).** Decir que la cota de $d\log K/d\rho$ sale de las cotas inferiores certificadas de $\sum p-2$.

## Veredicto global

Las correcciones de la revisión 4 están bien. La forma cerrada del Teorema 6 queda [D]. El Lema C y el Teorema 9 son correctos como [D]: sus certificados se reproducen con código independiente y el álgebra está verificada. Con esto el mapa de fases queda completo en el marco normalizado con $|\theta_l|<1$, salvo la estructura en σ = −2 fuera de (−1,−1,0), que sigue [C]. Antes de dar el documento por cerrado hay que actualizar los rótulos viejos (R1–R3).
