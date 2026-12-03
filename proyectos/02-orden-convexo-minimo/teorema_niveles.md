# Niveles $c=4,5,6,7$ ($\mathcal N_4,\dots,\mathcal N_7$) y la conjetura C3 para $L=3$

Estado: **DEMOSTRADO, con prueba asistida por computadora, y revisado.** Los niveles $c=4,5$ están revisados en `revision_niveles_4_5.md` (ee1d768) y los niveles $c=6,7$ en `revision_niveles_6_7.md` (89af55f). Las dos revisiones son chequeos independientes hechos con asistencia de IA y aceptan los niveles como demostrados, asistidos por computadora.
- Las 47 + 75 + 116 + 172 clases de los niveles $c=4..7$ cierran con certificados de Farkas exactos en $\mathbb Q$, y lo mismo las 26 de $c=3$ como control.
- Junto con el Teorema R (`reduccion_niveles.md`, revisado), $c=3$ (`teorema_c3.md`, revisado), K3 y el caso $T\le1$, esto prueba la conjetura C3 para $L=3$, asistida por computadora: para toda familia finita de pmf no crecientes en $\{0,1,2,3\}$ existe la suma mínima en orden convexo. El enunciado preciso está en `teorema_L3.md`.

Autor: Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La IA se usó para explorar ideas y para escribir y correr la verificación por computadora.

## Enunciado
$\mathcal N_c$: para toda familia finita de pmf no crecientes en $\{0,1,2,3\}$ con $\mu=\sum_iEX_i\in[c,c+1)$, existe un acoplamiento con $S\in\{c,c+1\}$ c.s. (y entonces su ley es la suma mínima en orden convexo).

## Prueba
Es la misma de `teorema_c3.md`, cambiando 3 por $c$:
- **Optimizador.** $\bar\pi$ es un punto del interior relativo de la cara de óptimos lexicográficos de $(Ef_c,\ ES^2)$, con $f_c(s)=(s-c)_+$.
- **(G) GAP$(3,c)$.** No hay a la vez un punto del soporte con $S\le c$ y otro con $S\ge c+2$.
- **(B) Cota inferior.** Si $S\le c+1$ en todo el soporte, no hay a la vez un punto con $S\le c-1$ y otro con $S=c+1$.
- **Cierre.** Con $\mu\in[c,c+1)$, (G) y (B) dan $S\in\{c,c+1\}$ en $\mathrm{supp}(\bar\pi)$, y por inclusión de soportes lo mismo vale en todo óptimo.
- **Catálogo.** Se toman los extremos $x$ (suma mínima) e $y$ (suma máxima) del soporte de $\bar\pi$. Las clases de pares $(x,y)$ salen de `exp67_mu_mayor_3.catalogo`. Cómo se genera y por qué es completo para todo $n$: ver la sección siguiente.
- **Búsqueda.** Hipótesis sobre $\bar\pi$, con R1–R4 en la raíz (motor de exp65) y R5 (conjuntos incompatibles de 2 o 3 tipos, ∃ presentes ∀ ubicaciones, ciclos de hasta 5 puntos, Lema C). En cada nodo se propaga R3 a las exclusiones de rama, que es la regla de exp78, revisada en `revision_niveles.md`.
- **Hojas.** Certificado de Farkas exacto con la monotonía (especiales con $v=0,1,2$; genéricas agregadas con $v=1,2$) y $c\le\mu\le c+1$.
- **Qué usan las reglas de $f_c$.** Las reglas revisadas para $c=3$ (R1–R5, el Lema C y R3 propagada a las exclusiones) no usan la forma particular de $f_c$:
  - la Σ-CM y las cotas del catálogo usan sólo que $f_c$ es **convexa**;
  - el Lema C, R1, R2, R4 y R5 usan sólo que $\bar\pi$ minimiza lexicográficamente $(Ef_c,ES^2)$, porque un reordenamiento que mejora ese criterio contradice la optimalidad;
  - R3 y su propagación usan sólo que $\bar\pi$ está en el interior relativo de la cara óptima;
  - las hojas de Farkas no usan $f_c$, sólo la monotonía de las pmf y $c\le\mu\le c+1$.

  Por eso las pruebas de $c=3$ valen sin cambios para cada $c$.

## El catálogo de clases: cómo se genera y por qué es completo para todo $n$
Supongamos que (G) o (B) falla para $\bar\pi$, y sean $x$ e $y$ puntos del soporte de suma mínima y máxima.
- En (G), $S(x)\le c$ y $S(y)\ge c+2$.
- En (B), $S(x)\le c-1$ y $S(y)=c+1$.

En los dos casos, $D:=S(y)-S(x)\ge2$.

1. **Coordenadas nuevas de $y$.** Por Σ-CM frente a $x$ (Lema 2 de `lema_sigma_cm.md` con $f_c$, que sólo usa la convexidad de $f_c$), toda coordenada con $\delta_j=y_j-x_j>0$ cumple $\delta_j\ge D$. Como $\delta_j\le3$:
   - $D\le3$, es decir $S(y)\le S(x)+3$;
   - toda coordenada con $x_j=0<y_j$ tiene $y_j\ge D\ge2$.
2. **Coordenadas que cuentan.** Las coordenadas con $x_j=y_j=0$ no intervienen en el par. En la búsqueda son "genéricas", en cualquier cantidad, que es lo que hace a la abstracción por tipos independiente de $n$. Las demás son de dos clases:
   - $J_x=\{j:x_j>0\}$, con $|J_x|\le S(x)\le c$;
   - $J'=\{j:x_j=0<y_j\}$, con valores en $\{2,3\}$ y $\sum_{J'}y_j\le S(y)$.
   Módulo permutación de coordenadas, el par queda determinado por el multiconjunto de pares $(x_j,y_j)$ en $J_x\cup J'$, que es finito y no depende de $n$.
3. **Qué enumera `catalogo(c, rango_Sx, rango_Sy)`.** Recorre:
   - todo multiconjunto `xs` de valores en $\{1,2,3\}$ con suma en `rango_Sx` (los valores de $x$ en $J_x$);
   - todo vector `yx` en $\{0,..,3\}^{|J_x|}$ (los valores de $y$ en $J_x$, en el orden de `xs`);
   - todo multiconjunto `extra` de valores en $\{2,3\}$ (los valores de $y$ en $J'$);
   - y se queda con los pares con $S(y)$ en `rango_Sy`.

   La forma canónica es la lista ordenada de pares $(x_j,y_j)$. Los rangos son:
   - (G): `catalogo(c, 0..c, c+2..c+6)`, que contiene lo necesario, pues basta $S(x)\in[c-1,c]$ y $S(y)\le S(x)+3$;
   - (B): `catalogo(c, 0..c-1, {c+1})`.
4. **Filtro `par_valido`.** Descarta los pares que admiten un intercambio de bloque que mejora estrictamente $(\sum f_c,\sum S^2)$: dos puntos así no pueden estar juntos en el soporte de un óptimo (Lema 1 / Lema C). Ese filtro incluye la Σ-CM del par.
   - **El filtro no depende de $f$.** Un intercambio de bloque entre dos puntos conserva la suma total: lleva las sumas $(s_1,s_2)$ a $(s_1',s_2')$ con $s_1'+s_2'=s_1+s_2$. Sea $m=\max(s_1,s_2)$ y $m'=\max(s_1',s_2')$.
     - Si $m'<m$, el par nuevo está mayorizado estrictamente: $\sum S^2$ baja estrictamente y $\sum f$ no sube, para **toda** $f$ convexa. Hay mejora lexicográfica.
     - Si $m'>m$, $\sum S^2$ sube y $\sum f$ no baja. No hay mejora.
     - Si $m'=m$, las dos sumas no cambian y el intercambio es neutro.

     Así, "mejora para $(\sum f,\sum S^2)$" equivale a $m'<m$ para toda $f$ convexa, y `par_valido` es exactamente la Σ-CM del par. **El filtro no depende de $f$.** El catálogo sí depende de $c$, a través de los rangos de sumas: 26, 47, 75, 116 y 172 clases para $c=3..7$. Por eso no cambia nada que `exp77_nivel.py` aplique el filtro con $f_2$, antes de fijar $f_c$. Las revisiones de $c=4,5$ y $c=6,7$ reconstruyeron el catálogo por su cuenta y es idéntico.
5. **Dentro de cada clase.** La búsqueda acota el soporte por $S\in[S(x),S(y)]$ (extremos) y por $S\in[S(y)-3,S(x)+3]$ (Σ-CM frente a $x$ y a $y$).

Así, toda violación de (G) o (B), con cualquier $n$, cae en una clase del catálogo, y cada clase se refuta con un árbol finito cuyas hojas son certificados exactos que valen para cualquier cantidad de coordenadas genéricas.

**Lo único nuevo respecto de exp78 (revisado) está en dos piezas:**
1. **`exp80_rapido.py`: `hay_mejora` acelerada.** Se memoiza por (sumas, multiconjunto de columnas no constantes), y los estados de la programación dinámica se guardan ordenados. Es exacta por simetría: el conjunto de vectores de sumas alcanzables es cerrado por permutar los puntos, y el criterio $(\sum f_c,\sum S^2)$ es simétrico.
   - 0 discrepancias con la original en 3000 casos al azar.
   - Registros idénticos en $c=3$, G13.
   - Además todo se re-verificó con la original (ver abajo).
2. **`exp83_peso.py`: orden de ramificación.** Entre los incompatibles del soporte primal se elige el de mayor peso primal mínimo. Sólo cambia el orden: la regla, las ramas ("excluir $t$" para cada $t\in I$) y las hojas son las de exp78.

## Resultados (un solo método: `exp77_nivel.py` con `MOTOR_R5=exp83_peso`)
| $c$ | clases (G + B) | hojas, todas Farkas exacto | nodos internos | tiempo (suma por clase) | registro |
|---|---|---|---|---|---|
| 3 (control) | 19 + 7 | 601 | 568 | 16 s | `exp77_c3_registro_exp83.txt.gz` |
| 4 | 32 + 15 | 34 908 | 36 344 | 890 s | `exp77_c4_registro_exp83.txt.gz` |
| 5 | 48 + 27 | 17 701 | 18 466 | 429 s | `exp77_c5_registro_exp83.txt.gz` |
| 6 | 75 + 41 | 590 | 508 | 150 s | `exp77_c6_registro_exp83.txt.gz` |
| 7 | 108 + 64 | 714 | 575 | 729 s | `exp77_c7_registro_exp83.txt.gz` |

Salidas por clase: `exp83_nivel_c<c>.txt`. Los sha256 de los registros están en `exp83_registros_sha256.txt`. Ahí la línea "(texto)" es el hash del **contenido descomprimido** del .gz, porque los .txt ya no están en el disco; la otra línea es el hash del .gz. Comando: `exp83_niveles.sh`, que corre `MOTOR_R5=exp83_peso SUFIJO=_exp83 python -u exp77_nivel.py c 3 150` para $c=3..7$.

## Re-verificación con la `hay_mejora` original (`exp84_verifica_nivel.py`)
En exp78 y exp83, `hay_mejora` interviene sólo en dos lugares:
- (a) la raíz: el cierre de presentes y los tipos permitidos $T$;
- (b) la incompatibilidad de los conjuntos de R5, que depende sólo del conjunto y de los presentes de la raíz.

Por cada clase se recalculan (a) con la versión original y la acelerada, y se comprueba que todo conjunto elegido en un nodo interno es incompatible con la original. Las hojas no usan `hay_mejora`: son certificados exactos sobre vivos($T$, excl).

Resultado (`exp84_c3a5.txt`, sobre los árboles **exp83** de la tabla de arriba): $c=3$: 165; $c=4$: 844; $c=5$: 728. Estos números son la **suma sobre las clases** de los incompatibles distintos de cada clase; un mismo conjunto que aparece en dos clases cuenta dos veces. En los tres niveles las raíces son iguales, no hay fallas y todas las hojas son Farkas exacto. Para $c=6$ y $c=7$, exp84 se cortó a mano sin resultado, para dejarles la CPU a los revisores: recalcular $T$ con la versión original es lento en las clases con muchos presentes. **El chequeo completo de $c=6,7$ es la revisión independiente** (`revision_niveles_6_7.md`), no exp84. Ahí se verificaron todas las hojas (590 + 714) y todos los nodos internos (508 + 575) con código exacto escrito desde cero, con 0 fallas.

*Nota sobre el control de exp80.* `exp80_rapido.control()` usaba una sola caché para varios $c$, con una clave que no incluye $c$, así que el control era imperfecto. Las corridas reales no se ven afectadas, porque cada proceso usa un solo $c$. El control ahora vacía la caché en cada caso; el motor no cambió.

## Otras corridas (concuerdan)
- **Primera pasada con exp80** (orden de exp78), registros en `exp80_*`, `exp81_*` y `exp77_c{6,7}_registro_exp80.txt.gz`:
  - c = 4, G20: 23 161 hojas;
  - c = 5, B17: 20 179 hojas;
  - c = 6: todas las clases menos G73; por ejemplo G68 con 123 029 hojas y B40 con 59 712;
  - c = 7: todas menos G107 y B63.
  - G20 y B17 de **esta** corrida (árboles exp80, con el orden de exp78) también se re-verificaron con la original (`exp82_*`): 491 y 476 incompatibles distintos. Son otros árboles que los de exp83. En los árboles exp83, la revisión de $c=4,5$ cuenta 403 incompatibles distintos en G20 y 443 en B17.
- **exp83 por separado** cierra las tres que faltaban: c = 6 G73 (270 hojas), c = 7 G107 (182) y c = 7 B63 (310).

## Qué falta
- $c=4,5$: revisados (`revision_niveles_4_5.md`). Ahí se reconstruyó el catálogo por fuerza bruta, se re-verificaron todas las hojas y todos los nodos internos con código exacto propio, se confirmó exp80 como equivalencia exacta (0 discrepancias en 8000 estados) y coinciden los sha256.
- $c=6,7$: revisados (`revision_niveles_6_7.md`). Ahí se reconstruyó el catálogo por su cuenta y salió idéntico, se verificaron todas las hojas y todos los nodos internos con código exacto desde cero, con 0 fallas, y coinciden los sha256.
- Queda la nota y, si es viable, Lean para las partes en papel.
