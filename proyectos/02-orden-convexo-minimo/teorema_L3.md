# Teorema L3: suma mínima en orden convexo para pmf no crecientes en {0,1,2,3}

**Estado: DEMOSTRADO, con prueba asistida por computadora.** K3, los niveles 3–7 y el Teorema R tienen revisión independiente. Esas revisiones son chequeos independientes hechos con asistencia de IA: `revision_K3.md`, `revision_c3.md`, `revision_niveles.md`, `revision_niveles_4_5.md` y `revision_niveles_6_7.md`. El caso $T\le1$ está en `teorema_L2.md`, revisado en `revision_teorema_A.md`.

| Pieza | Estado |
|---|---|
| Caso $T\le1$ | en papel, revisado (`teorema_L2.md`, `revision_teorema_A.md`) |
| K3 ($T>1$, $\mu<3$) | asistido por computadora, revisado (`lema_sigma_cm.md`, `revision_K3.md`) |
| Nivel $c=3$ | asistido por computadora, revisado (`teorema_c3.md`, `revision_c3.md`) |
| Teorema R (reducción a $c=3..7$) | en papel, revisado (`reduccion_niveles.md`, `revision_niveles.md`) |
| Niveles $c=4,5$ | asistidos por computadora, revisados (`teorema_niveles.md`, `revision_niveles_4_5.md`) |
| Niveles $c=6,7$ | asistidos por computadora, revisados (`teorema_niveles.md`, `revision_niveles_6_7.md`) |
| **Segunda prueba de $\mu\ge3$:** $\mathcal D_3$ | reducción en papel más 60 acoplamientos exactos, revisada (`DL.md`, `revision_DL.md`, chequeo independiente asistido por IA) |

Autor: Amadeo Rodríguez Ribas (Facultad de Ciencias Económicas, Universidad de Buenos Aires; ORCID 0009-0006-9363-9605). La IA se usó para explorar y probar ideas, para escribir y correr la verificación por computadora y para los chequeos independientes.

## Enunciado
**Teorema L3.** Sean $n\ge1$ y $p_1,\dots,p_n$ leyes de probabilidad en $\{0,1,2,3\}$, cada una **no creciente**: $p_i(0)\ge p_i(1)\ge p_i(2)\ge p_i(3)$. Sea $\Pi(p_1,\dots,p_n)$ el conjunto de acoplamientos, es decir, leyes de vectores $(X_1,\dots,X_n)$ con $X_i\sim p_i$ y dependencia arbitraria. Sean $S=\sum_iX_i$, $\mu=\sum_iEX_i$ y $T=\sum_ip_i(\{1,2,3\})$.

Entonces existe $\pi^*\in\Pi$ tal que, si $S^*$ es la suma bajo $\pi^*$, vale $S^*\le_{cx}S$ para todo $\pi\in\Pi$, es decir $E\varphi(S^*)\le E\varphi(S)$ para toda $\varphi$ convexa. Más precisamente:
1. **$T\le1$.** El acoplamiento excluyente, con a lo sumo un $X_i\ne0$, es mínimo.
2. **$T>1$ y $\mu<3$.** Existe un acoplamiento mínimo, con $S^*\in\{1,2,3\}$ c.s. (K3).
3. **$\mu\ge3$** (y entonces $T>1$). Existe un acoplamiento con $S^*\in\{\lfloor\mu\rfloor,\lfloor\mu\rfloor+1\}$ c.s.; esa ley de dos puntos consecutivos es la mínima.

Es la conjetura C3 del proyecto con soporte $\{0,..,3\}$ ($L=3$), en la versión discreta del problema de Jakobsons–Han–Wang (2016) sobre sumas de riesgos con densidades decrecientes.

## Estructura de la prueba
- **(1) $T\le1$.** Para $k\ge0$ vale $(\sum x_i-k)_+\ge\sum(x_i-k)_+$ si $x\ge0$, y el acoplamiento excluyente, que existe porque $T\le1$, alcanza la igualdad (`teorema_L2.md`). El argumento no depende del soporte.
- **(2) K3.** Σ-CM del óptimo lexicográfico de $(Ef_2, ES^2)$, tomado en el interior relativo de la cara óptima ($\bar\pi$), y una búsqueda finita por tipos con certificados de Farkas exactos (`lema_sigma_cm.md`, Lemas 1–8 y Teorema K3).
- **(3) $\mu\ge3$.** Sea $\mathcal N_c$ la afirmación "si $\mu\in[c,c+1)$, hay un acoplamiento con $S\in\{c,c+1\}$".
  - **Teorema R** (`reduccion_niveles.md`): $\mathcal N_3,\dots,\mathcal N_7$ implican $\mathcal N_c$ para todo $c\ge3$.
    - Como $EX_i\le3/2$, una familia con $\mu\ge15/2$ se parte en dos grupos con $\mu_J\ge3$.
    - Por inducción en $n$, cada grupo tiene una suma en dos enteros consecutivos.
    - El lema de pegado acopla las dos sumas de forma contramonótona y da una suma en dos enteros consecutivos.
  - **$\mathcal N_3,\dots,\mathcal N_7$** (`teorema_c3.md`, `teorema_niveles.md`). Para cada $c$:
    - (G) GAP$(3,c)$ y (B) cota inferior, para $\bar\pi$ óptimo lexicográfico de $(Ef_c, ES^2)$;
    - un catálogo finito de pares extremos $(x,y)$, completo para todo $n$;
    - por clase, un árbol finito con reglas R1–R5 y R3 propagada a las exclusiones, cuyas hojas son certificados de Farkas exactos en $\mathbb Q$.

    | $c$ | clases | hojas | nodos internos |
    |---|---|---|---|
    | 3 | 26 | 601 | 568 |
    | 4 | 47 | 34 908 | 36 344 |
    | 5 | 75 | 17 701 | 18 466 |
    | 6 | 116 | 590 | 508 |
    | 7 | 172 | 714 | 575 |

    (Para $c=3$, la tabla da la corrida exp83. La prueba original de `teorema_c3.md`, revisada en `revision_c3.md`, usa otro árbol: 9 + 1 + 2636 hojas con R5 y el resto con el motor de exp65.)

    Registros, con nodos internos: `experimentos/exp77_c<c>_registro_exp83.txt.gz` (los .gz son la referencia). Sus sha256 están en `experimentos/exp83_registros_sha256.txt`.

    El catálogo depende de $c$ a través de los rangos de sumas, pero el filtro de pares no depende de $f$. Las reglas sólo usan la convexidad de $f_c$ y la optimalidad lexicográfica de $\bar\pi$ (ver `teorema_niveles.md`).
  - **Segunda prueba, independiente: $\mathcal D_3$** (`DL.md`, revisada en `revision_DL.md`, chequeo independiente asistido por IA). No usa $\bar\pi$, ni tipos, ni árboles de Farkas, ni el Teorema R.
    - Para $c\ge3$, el conjunto de familias con un acoplamiento con $S\in\{c,c+1\}$ es convexo.
    - Los vértices de $\mathcal C^n\cap\{c\le\mu\le c+1\}$ son tuplas de uniformes $U_k$ con a lo sumo una componente en una arista.
    - Los pares $U_v,U_v$ se quitan por inducción en $n$.
    - Quedan 24 + 36 = 60 familias irreducibles, cada una con un acoplamiento exacto en $\mathbb Q$.

    Así, la parte $\mu\ge3$ del Teorema L3 tiene dos pruebas.
  - **Minimalidad.** Toda variable entera con media $\mu$ domina en orden convexo a la ley entera de dos puntos consecutivos con esa media.

## Qué falta
- La nota, y Lean para las partes en papel (Teorema R y caso $T\le1$), si es viable.
- **$L=4,5$** (`DL.md`, revisado para $L\le5$, chequeo independiente asistido por IA): con $\mu\ge L$ la suma mínima existe y es de dos puntos consecutivos ($\mathcal D_4$, $\mathcal D_5$). El caso $T\le1$ vale para todo $L$. Para C3 con $L=4,5$ falta sólo la conjetura K4 o K5: $T>1$ y $\mu<L$.
- $L=6,7$: $\mathcal D_6$ y $\mathcal D_7$ tienen la verificación finita exacta hecha, sin revisión independiente.
- Siguen abiertos: $\mathcal D_L$ para todo $L$ (el caso (A1) ya está probado para todo $L$ por el lema del triángulo, `triangulo_prueba.md`, revisado en `revision_triangulo_prueba.md`; queda $\mathcal D_L\Longleftarrow$ (A2-3) y (A2-4\*), ver `triangulo_uniformes.md`), K$_L$ para $L\ge4$, C1 (log-cóncavas) y C2 (homogéneas unimodales).
