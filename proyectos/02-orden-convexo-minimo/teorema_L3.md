# Teorema L3: suma mínima en orden convexo para pmf no crecientes en {0,1,2,3}

**Estado: prueba ASISTIDA POR COMPUTADORA. Los niveles 4–5 están revisados; los niveles 6–7 TODAVÍA están en revisión independiente.**

| Pieza | Estado |
|---|---|
| Caso $T\le1$ | en papel, revisado (`teorema_L2.md`) |
| K3 | asistido por computadora, revisado (`lema_sigma_cm.md`, `revision_K3.md`) |
| Nivel $c=3$ | asistido por computadora, revisado (`teorema_c3.md`, `revision_c3.md`) |
| Teorema R | en papel, revisado (`reduccion_niveles.md`, `revision_niveles.md`) |
| Niveles $c=4,5$ | asistidos por computadora, revisados (`teorema_niveles.md`, `revision_niveles_4_5.md`) |
| Niveles $c=6,7$ | asistidos por computadora, **en revisión** (`teorema_niveles.md`) |

Hasta que se revisen los niveles 6–7, el teorema se informa como "verificado por computadora, con los niveles 6–7 sin revisar".

Autor: Amadeo Rodríguez Ribas (Facultad de Ciencias Económicas, Universidad de Buenos Aires; ORCID 0009-0006-9363-9605). La IA se usó para explorar y probar ideas, y para escribir y correr la verificación por computadora.

## Enunciado
Sean $X_1,\dots,X_n$, con $n$ arbitrario, variables con pmf **no crecientes** en $\{0,1,2,3\}$: $P(X_i=0)\ge P(X_i=1)\ge P(X_i=2)\ge P(X_i=3)$. Sean $\mu=\sum_iEX_i$ y $T=\sum_iP(X_i\ge1)$. Entre todos los acoplamientos de $(X_1,\dots,X_n)$ existe uno cuya suma $S$ es **mínima en orden convexo**. Más precisamente:
1. si $T\le1$, la mínima es la del acoplamiento excluyente (a lo sumo un $X_i\ne0$);
2. si $T>1$ y $\mu<3$, existe una mínima, con soporte en $\{1,2,3\}$ (K3);
3. si $\mu\ge3$ (que implica $T>1$), existe un acoplamiento con $S\in\{\lfloor\mu\rfloor,\lfloor\mu\rfloor+1\}$ c.s., y esa ley de dos puntos consecutivos es la mínima.

Es la conjetura C3 del proyecto para soporte $\{0,..,3\}$ ($L=3$), en su versión discreta (Jakobsons–Han–Wang 2016).

## Estructura de la prueba
- **(1) $T\le1$.** Para $k\ge0$ vale $(\sum x_i-k)_+\ge\sum(x_i-k)_+$, y el acoplamiento excluyente alcanza la igualdad (`teorema_L2.md`, caso $T\le1$; el argumento no depende del soporte).
- **(2) K3.** Σ-CM del óptimo lexicográfico de $(Ef_2, ES^2)$, tomado en el interior relativo de la cara óptima ($\bar\pi$), más una búsqueda finita por tipos con certificados de Farkas exactos (`lema_sigma_cm.md`, Lemas 1–8 y Teorema K3).
- **(3) $\mu\ge3$.** Sea $\mathcal N_c$ la afirmación "si $\mu\in[c,c+1)$, hay un acoplamiento con $S\in\{c,c+1\}$".
  - **Teorema R** (`reduccion_niveles.md`): $\mathcal N_3,\dots,\mathcal N_7\Rightarrow\mathcal N_c$ para todo $c\ge3$.
    - Como $EX_i\le3/2$, una familia con $\mu\ge15/2$ se parte en dos grupos con $\mu_J\ge3$.
    - Por inducción en $n$, cada grupo tiene una suma en dos enteros consecutivos.
    - El Lema de pegado los acopla de forma contramonótona y da una suma en dos enteros consecutivos.
  - **$\mathcal N_3$** (`teorema_c3.md`, revisado).
  - **$\mathcal N_4,\dots,\mathcal N_7$** (`teorema_niveles.md`): el mismo esquema que $\mathcal N_3$.
    - (G) GAP$(3,c)$ y (B) cota inferior, para $\bar\pi$ óptimo lexicográfico de $(Ef_c, ES^2)$.
    - Catálogo finito de pares extremos $(x,y)$, completo para todo $n$.
    - Por clase, un árbol finito con reglas R1–R5 y R3 propagada a las exclusiones; las hojas son certificados de Farkas exactos en $\mathbb Q$.

    | $c$ | clases | hojas | nodos internos |
    |---|---|---|---|
    | 4 | 47 | 34 908 | 36 344 |
    | 5 | 75 | 17 701 | 18 466 |
    | 6 | 116 | 590 | 508 |
    | 7 | 172 | 714 | 575 |

    Los registros, con nodos internos, están en `experimentos/exp77_c<c>_registro_exp83.txt.gz`, y sus sha256 en `experimentos/exp83_registros_sha256.txt` (la línea "(texto)" es el hash del contenido descomprimido). Las reglas sólo usan la convexidad de $f_c$ y la optimalidad lexicográfica de $\bar\pi$, y el catálogo no depende de $c$ (ver `teorema_niveles.md`).
  - **Minimalidad.** Toda variable entera con media $\mu$ domina en orden convexo a la ley entera de dos puntos consecutivos con esa media.

## Qué falta
- Niveles 4–5: revisados (`revision_niveles_4_5.md`). Niveles 6–7: revisión independiente en curso.
- Después: apunte, nota y, si es viable, Lean para las partes en papel (Teorema R, caso $T\le1$).
