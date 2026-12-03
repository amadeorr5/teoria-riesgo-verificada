# Teorema C3, nivel $c=3$: pmf no crecientes en $\{0,..,3\}$ con $\mu\in[3,4)$

Estado: **DEMOSTRADO, con prueba asistida por computadora** (verificación finita con certificados exactos en $\mathbb Q$, independiente de $n$). Pendiente: revisión independiente.

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas y escribir y correr la verificación por computadora.

## Enunciado
Sean $X_1,\dots,X_n$ con pmf no crecientes en $\{0,1,2,3\}$ ($n$ arbitrario) y $\mu=\sum_i E X_i\in[3,4)$. Entonces existe un acoplamiento cuya suma $S$ está soportada en $\{3,4\}$. En particular existe el mínimo en orden convexo de $S$ entre todos los acoplamientos: es la ley de dos puntos $P(S=4)=\mu-3$, $P(S=3)=4-\mu$.

La segunda frase sale de la primera: toda variable entera con media $\mu$ domina en orden convexo a la ley entera de dos puntos consecutivos con esa media.

## Notación
Igual que en `lema_sigma_cm.md`: $f_c(s)=(s-c)_+$, intercambio de bloque (Lema 1), Σ-CM, tipos, presentes, especiales y genéricas, reglas R1–R4 y hojas de Farkas (Lema 8).

Sea $F$ la cara de acoplamientos lexicográficamente óptimos para $(E f_3,\ E S^2)$ y $\bar\pi$ un punto de su interior relativo. Su soporte contiene al de todo óptimo. **Todas las hipótesis de la búsqueda se refieren a $\bar\pi$** (ver la corrección de la revisión de K3 en `lema_sigma_cm.md`, Lema 8).

## Estructura de la prueba
Se prueban dos afirmaciones sobre $\mathrm{supp}(\bar\pi)$:
- **(G) GAP(3,3):** no hay a la vez un punto con $S\le3$ y otro con $S\ge5$.
- **(B) cota inferior:** si $S\le4$ en todo el soporte, no hay a la vez un punto con $S\le2$ y otro con $S=4$.

*Cómo se concluye.* Como $\mu<4$, hay un punto con $S\le3$, y (G) da $S\le4$ en todo el soporte. Si hubiera un punto con $S\le2$, entonces, como $\mu\ge3$, tendría que haber uno con $S=4$, contra (B). Así que $S\in\{3,4\}$ en $\mathrm{supp}(\bar\pi)$. $\square$

*Reducción a pares ("extremos").* En (G) se toma $x$ = punto de suma mínima e $y$ = punto de suma máxima de $\mathrm{supp}(\bar\pi)$; en (B) igual, con $S(y)=4$. Entonces todo el soporte tiene $S\in[S(x),S(y)]$, y además $S\in[S(y)-3,\ S(x)+3]$ por Σ-CM frente a $x$ y frente a $y$. El par $(x,y)$ cumple Σ-CM y no admite un intercambio de par que mejore. El catálogo de esas clases de pares, módulo permutación de coordenadas, se calcula por enumeración (`exp67_mu_mayor_3.py`, función `catalogo`): **19 clases en (G) y 7 en (B)**.

## Verificación por clases
**(B), 7/7 clases**, motor del Lema 8 (`exp67_mu_mayor_3.py 3 B extremos prof=10`, salida en `experimentos/exp72_c3_B.txt`). Todas cierran; cada hoja cierra por certificado de Farkas exacto o por una mejora entre presentes (R4) o un presente excluido (R1–R3).

**(G), 16 de las 19 clases**, mismo motor, con extremos y sin usar $\mu$ (`exp67_mu_mayor_3.py 3 G extremos prof=10`, salida en `experimentos/exp72_c3_G16.txt`).

**(G), las 3 clases con $x=3e_m$**, es decir $y\in\{2e_m+3e_i,\ 3e_m+2e_i,\ 3e_m+3e_i\}$. El motor del Lema 8 no las cierra: la búsqueda agrega sin fin puntos $3e_j$, $e_m+3e_j$, $2e_m+3e_j$ en genéricas nuevas. Se cierran con una regla más, **R5**, y una ramificación distinta (`experimentos/exp71_incompatibles.py`):
- **R5 (incompatibilidad).** Un conjunto $I$ de 2 o 3 tipos permitidos (no presentes) es *incompatible* si, para **toda** ubicación relativa de sus valores genéricos (compartiendo o no coordenadas genéricas), los puntos materializados, junto con a lo sumo $5-|I|$ presentes, admiten un reordenamiento coordenada a coordenada que mejora $(\sum f_3,\ \sum S^2)$. Entonces los tipos de $I$ no pueden estar todos en $\mathrm{supp}(\bar\pi)$ (Lema 1 generalizado a ciclos: el reordenamiento conserva marginales). La enumeración de ubicaciones es finita porque los tipos son finitos; no depende de $n$.
- **Ramificación.** Nodo = conjunto $E$ de tipos excluidos (hipótesis: ningún punto de $\mathrm{supp}(\bar\pi)$ es de esos tipos). Si hay certificado de Farkas exacto con los tipos permitidos menos $E$ (multiplicadores de monotonía como en el Lema 8, más los de $3\le\mu\le4$), la hoja cierra. Si no, se toma la solución primal, un incompatible $I$ contenido en su soporte, y se abren las ramas "excluir $t$" para cada $t\in I$. Las ramas cubren todos los casos porque no todos los tipos de $I$ pueden estar en el soporte. Los nodos se memorizan por $E$.
- R5 no usa intercambios neutros, así que no depende de la elección de $\bar\pi$ más allá de que $x$, $y$ sean extremos.

Resultados:

| Clase ($x=3e_m$) | Incompatibles (≤ puntos) | Hojas (todas Farkas exacto) | Registro |
|---|---|---|---|
| $y=2e_m+3e_i$ | 28 (≤4) | 9 | `exp71_prueba.txt` |
| $y=3e_m+3e_i$ | 0 | 1 (raíz) | `exp71_prueba.txt` |
| $y=3e_m+2e_i$ | 118 (≤5) | 2636 | `exp71_claseB_5.txt` |

La clase $y=3e_m+2e_i$ necesita incompatibles de 5 puntos: con ≤4 queda una hoja abierta cuya realización tiene un ciclo de mejora de 5 puntos, $\{(0,3,1),(1,2,1),(2,0,2),(3,0,0),(3,2,0)\}$.

## Controles numéricos
- GAP(3,3): 100/100 instancias al azar con $n=4..7$, $\mu\in[3,4)$ (exp68).
- MILP sobre las tres clases duras con $n=4$ y $n=5$: no hay ningún acoplamiento lexicográfico con esos pares en el soporte (exp69: infactible en los 6 casos).
- Las soluciones primales "espurias" del motor (exp70) se realizan como acoplamientos verdaderos y no son óptimas: les falta exactamente un ciclo de mejora de 3, 4 o 5 puntos, que es lo que agrega R5.

## Qué falta
- Revisión independiente (en particular de R5 y de la enumeración de ubicaciones).
- Para $c\ge4$ la abstracción no es uniforme en $c$; queda abierto.
