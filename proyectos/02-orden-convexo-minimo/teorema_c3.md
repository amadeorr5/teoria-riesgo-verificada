# Teorema C3, nivel $c=3$: pmf no crecientes en $\{0,..,3\}$ con $\mu\in[3,4)$

Estado: **DEMOSTRADO, con prueba asistida por computadora** (verificación finita con certificados exactos en $\mathbb Q$, independiente de $n$). **Revisado** (`revision_c3.md`, commit d70ffd8): las 2646 hojas y los 3602 nodos internos se re-verificaron en aritmética exacta con código propio; las correcciones de redacción de esa revisión están aplicadas acá.

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas y escribir y correr la verificación por computadora.

## Enunciado
Sean $X_1,\dots,X_n$ con pmf no crecientes en $\{0,1,2,3\}$ ($n$ arbitrario) y $\mu=\sum_i E X_i\in[3,4)$. Entonces existe un acoplamiento cuya suma $S$ está soportada en $\{3,4\}$. En particular existe el mínimo en orden convexo de $S$ entre todos los acoplamientos: es la ley de dos puntos $P(S=4)=\mu-3$, $P(S=3)=4-\mu$.

La segunda frase sale de la primera: toda variable entera con media $\mu$ domina en orden convexo a la ley entera de dos puntos consecutivos con esa media.

## Notación
Igual que en `lema_sigma_cm.md`: $f_c(s)=(s-c)_+$, intercambio de bloque (Lema 1), Σ-CM, tipos, presentes, especiales y genéricas, reglas R1–R4 y hojas de Farkas (Lema 8).

Sea $F$ la cara de acoplamientos lexicográficamente óptimos para $(E f_3,\ E S^2)$ (argmin de un objetivo lineal sobre el argmin de otro) y $\bar\pi$ un punto de su interior relativo. Su soporte contiene al de todo óptimo. **Todas las hipótesis de la búsqueda se refieren a $\bar\pi$** (ver la corrección de la revisión de K3 en `lema_sigma_cm.md`, Lema 8). Todo óptimo es Σ-CM (Lema 2 de `lema_sigma_cm.md` con $f_3$ en lugar de $f_2$: sólo usa que $f_3$ es convexa).

**Lema C (Lema 1 generalizado a ciclos).** Sean $z^1,\dots,z^k$ puntos **distintos** del soporte de $\pi$ y $w^1,\dots,w^k$ puntos tales que, en cada coordenada $i$, $(w^1_i,\dots,w^k_i)$ es una permutación de $(z^1_i,\dots,z^k_i)$. Para $0<\varepsilon\le\min_j\pi(z^j)$, $\pi'=\pi-\varepsilon\sum_j\delta_{z^j}+\varepsilon\sum_j\delta_{w^j}$ es un acoplamiento con las mismas marginales: en cada coordenada $i$ y valor $v$ se quita y se agrega la misma masa, $\varepsilon\,\#\{j: z^j_i=v\}=\varepsilon\,\#\{j: w^j_i=v\}$. Si el reordenamiento mejora estrictamente $(\sum_j f_3(S(\cdot)),\ \sum_j S(\cdot)^2)$ en orden lexicográfico, $\pi'$ mejora estrictamente $(E f_3, E S^2)$, así que $\pi$ no es óptimo. $\square$

## Estructura de la prueba
Se prueban dos afirmaciones sobre $\mathrm{supp}(\bar\pi)$:
- **(G) GAP(3,3):** no hay a la vez un punto con $S\le3$ y otro con $S\ge5$.
- **(B) cota inferior:** si $S\le4$ en todo el soporte, no hay a la vez un punto con $S\le2$ y otro con $S=4$.

*Cómo se concluye.* (G) y (B) se prueban **para $\bar\pi$**. Como $\mu<4$, hay un punto con $S\le3$, y (G) da $S\le4$ en todo el soporte. Si hubiera un punto con $S\le2$, entonces, como $\mu\ge3$, tendría que haber uno con $S=4$, contra (B). Así que $S\in\{3,4\}$ en $\mathrm{supp}(\bar\pi)$, y por inclusión de soportes lo mismo vale para **todo** acoplamiento óptimo; en particular existe uno, y su suma es el mínimo convexo. (La optimalidad lexicográfica es sólo el instrumento de la contradicción; la minimalidad convexa sale de que la ley es de dos puntos consecutivos.) $\square$

*Reducción a pares ("extremos").* En (G) se toma $x$ = punto de suma mínima e $y$ = punto de suma máxima de $\mathrm{supp}(\bar\pi)$; en (B) igual, con $S(y)=4$. Entonces todo el soporte tiene $S\in[S(x),S(y)]$, y además $S\in[S(y)-3,\ S(x)+3]$ por Σ-CM frente a $x$ y frente a $y$. Detalle de la cota: si $z$ está en el soporte con $D:=S(z)-S(x)>0$, la Σ-CM frente a $x$ con $I=\{j\}$ da que toda coordenada con $\delta_j=z_j-x_j>0$ cumple $\delta_j\ge D$; como $\delta_j\le3$, resulta $S(z)-S(x)\le3$ (igual frente a $y$). Un producto de intercambio neutro fuera de ese rango es una contradicción legítima, porque estaría en $\mathrm{supp}(\bar\pi)$. El par $(x,y)$ cumple Σ-CM y no admite un intercambio de par que mejore. El catálogo de esas clases de pares, módulo permutación de coordenadas, se calcula por enumeración (`exp67_mu_mayor_3.py`, función `catalogo`): **19 clases en (G) y 7 en (B)**.

## Verificación por clases
**(B), 7/7 clases**, motor del Lema 8 (`exp67_mu_mayor_3.py 3 B extremos prof=10`, salida en `experimentos/exp72_c3_B.txt`). Todas cierran; cada hoja cierra por certificado de Farkas exacto o por una mejora entre presentes (R4) o un presente excluido (R1–R3).

**(G), 16 de las 19 clases**, mismo motor, con extremos y sin usar $\mu$ (`exp67_mu_mayor_3.py 3 G extremos prof=10`, salida en `experimentos/exp72_c3_G16.txt`).

**(G), las 3 clases con $x=3e_m$**, es decir $y\in\{2e_m+3e_i,\ 3e_m+2e_i,\ 3e_m+3e_i\}$. El motor del Lema 8 no las cierra: la búsqueda agrega sin fin puntos $3e_j$, $e_m+3e_j$, $2e_m+3e_j$ en genéricas nuevas. Se cierran con una regla más, **R5**, y una ramificación distinta (`experimentos/exp71_incompatibles.py`):
- **R5 (incompatibilidad).** Un conjunto $I$ de 2 o 3 tipos permitidos (no presentes) es *incompatible* si **existe** un subconjunto $P$ de presentes, con $|P|\le5-|I|$, tal que **para toda** ubicación relativa de los valores genéricos de los tipos de $I$ (compartiendo o no coordenadas genéricas), los puntos materializados junto con $P$ admiten un reordenamiento coordenada a coordenada que mejora estrictamente $(\sum f_3,\ \sum S^2)$. Orden de cuantificadores: ∃ presentes ∀ ubicaciones, como en el código. Entonces los tipos de $I$ no pueden estar todos en $\mathrm{supp}(\bar\pi)$: si lo estuvieran, sus puntos tendrían una ubicación concreta, que es una de las enumeradas, y el Lema C contradiría la optimalidad de $\bar\pi$. La enumeración de ubicaciones es finita porque los tipos son finitos; no depende de $n$.
- **Ramificación.** Nodo = conjunto $E$ de tipos excluidos (hipótesis: ningún punto de $\mathrm{supp}(\bar\pi)$ es de esos tipos). Si hay certificado de Farkas exacto con los tipos permitidos menos $E$ (multiplicadores de monotonía como en el Lema 8, más los de $3\le\mu\le4$), la hoja cierra. Si no, se toma la solución primal, un incompatible $I$ contenido en su soporte, y se abren las ramas "excluir $t$" para cada $t\in I$. Las ramas cubren todos los casos porque no todos los tipos de $I$ pueden estar en el soporte. Los nodos se memorizan por $E$.
- **Hace falta $\bar\pi$.** R5 en sí no usa intercambios neutros, pero el conjunto $T$ de tipos permitidos de la raíz se calcula con R3, que sí los usa, y las exclusiones de rama son hipótesis sobre $\bar\pi$. Por eso, como en K3, $\bar\pi$ se toma en el interior relativo de $F$. (Una versión anterior de este texto decía lo contrario; era inexacto.)

Resultados:

| Clase ($x=3e_m$) | Incompatibles (≤ puntos) | Hojas (todas Farkas exacto) | Registro |
|---|---|---|---|
| $y=2e_m+3e_i$ | 28 (≤4) | 9 | `exp71_prueba.txt` |
| $y=3e_m+3e_i$ | 0 | 1 (raíz) | `exp71_prueba.txt` |
| $y=3e_m+2e_i$ | 118 (≤5) | 2636 | `exp71_claseB_5.txt` |

**Comandos y registros.**
- `python -u exp71_prueba.py > exp71_prueba.txt` (clases $y=2e_m+3e_i$ y $y=3e_m+3e_i$, incompatibles de ≤ 4 puntos).
- `python -u exp71_claseB.py 5 30 > exp71_claseB_5.txt` (clase $y=3e_m+2e_i$). La profundidad tiene que ser ≥ 19: con 16 la búsqueda termina ABIERTA. El default del script es ahora 30.
- Los registros traen cada hoja (ruta, $\lambda$ exacto) y cada **nodo interno** (conjunto $E$ de excluidos e incompatible $I$ elegido), así que certifican el árbol sin re-ejecutar. En el encabezado de esos dos registros, "hojas" cuenta todas las entradas: en `exp71_claseB_5.txt` son 6238 = 2636 hojas + 3602 nodos internos; en `exp71_prueba.txt`, 20 = 9 hojas + 11 nodos internos para $y=2e_m+3e_i$, y 1 hoja para $y=3e_m+3e_i$. (Desde ahora el script informa los dos números por separado.)
- Los $\lambda$ de las hojas de G16 y de (B) están en `exp72_c3_lambdas.txt` (opción `registro=` de exp67).

La clase $y=3e_m+2e_i$ necesita incompatibles de 5 puntos: con ≤4 queda una hoja abierta cuya realización tiene un ciclo de mejora de 5 puntos, $\{(0,3,1),(1,2,1),(2,0,2),(3,0,0),(3,2,0)\}$.

## Controles numéricos
- GAP(3,3): 100/100 instancias al azar con $n=4..7$, $\mu\in[3,4)$ (exp68).
- MILP sobre las tres clases duras con $n=4$ y $n=5$: no hay ningún acoplamiento lexicográfico con esos pares en el soporte (exp69: infactible en los 6 casos).
- Las soluciones primales "espurias" del motor (exp70) se realizan como acoplamientos verdaderos y no son óptimas: les falta exactamente un ciclo de mejora de 3, 4 o 5 puntos, que es lo que agrega R5.

## Qué falta
- Para $c\ge4$: ver `reduccion_niveles.md` (Teorema R: alcanza con los niveles $c=4,\dots,7$) y el intento 51 ($c=4$ con R5).
