# Revisión independiente: niveles $c=6$ y $c=7$ ($\mathcal N_6$, $\mathcal N_7$)

**Fecha:** 2026-12-03. **Autor del trabajo revisado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La revisión es asistida por IA, a pedido de Amadeo. El revisor es un agente de IA independiente del que hizo la búsqueda.

**Objeto de la revisión:**
- `teorema_niveles.md` (commits 5721f6b y 426ea7c) y `teorema_L3.md`;
- `experimentos/exp77_nivel.py`, `exp83_peso.py` y `exp80_rapido.py`;
- los registros `exp77_c6_registro_exp83.txt.gz` y `exp77_c7_registro_exp83.txt.gz` (commit 79ae3e1).

Los niveles $c=4,5$ están en `revision_niveles_4_5.md`.

**Código propio:** `experimentos/revision_niveles_6_7.py`, escrito de cero para esta revisión.
- No importa funciones del autor ni de revisiones anteriores.
- Los registros del autor se leen sólo como datos.
- La única excepción es la parte de control **X80**, marcada en el código. Importa `exp65`/`exp80` sólo para comparar su `hay_mejora` con la mía. No interviene en el catálogo ni en la verificación del árbol.

**Salidas:** `experimentos/revision_niveles_6_7_salida.txt`. Todo se corrió con 2 procesos como máximo.

**Contexto.** El autor informa que su re-verificación con la `hay_mejora` original (`exp84`) **no se completó** en $c=6,7$: sólo pasaron G73, G107 y B63. Para estos dos niveles, la verificación de abajo es la única completa. No usa `hay_mejora` de ninguna versión.

## Veredicto

| Nivel | Catálogo | Árbol (todas las clases, hojas y nodos internos) | Veredicto |
|---|---|---|---|
| $c=6$ | 75 G + 41 B. Igual al catálogo propio (multiconjuntos + fuerza bruta). | 116 clases. 590/590 hojas con Farkas verificado en $\mathbb Q$ y 508/508 nodos internos con incompatible confirmado por R5 propia. Cobertura completa y ninguna ABIERTA. | **Aceptado como probado (asistido por computadora)** |
| $c=7$ | 108 G + 64 B. Igual al catálogo propio. | 172 clases. 714/714 hojas y 575/575 nodos internos. Cobertura completa y ninguna ABIERTA. | **Aceptado como probado (asistido por computadora)** |

**Nada impide aceptar los dos niveles.** Las observaciones del final son de redacción y de higiene de los registros.

El veredicto se apoya en piezas ya revisadas:
- la abstracción por tipos, R1–R4, R5, el Lema C y la elección de $\bar\pi$ (`revision_c3.md`, `revision_K3.md`);
- la R3 propagada a las exclusiones (`revision_niveles.md`).

Esas pruebas usan sólo la convexidad de $f_c$ y la convexidad estricta de $S^2$, así que valen para todo $c$.

Con esto, y con `revision_niveles_4_5.md`, **los niveles $\mathcal N_3,\dots,\mathcal N_7$ quedan revisados**. Por el Teorema R, el Teorema L3 (C3 con $L=3$) queda probado con asistencia de computadora.

## (a) El catálogo de clases

**Construcción propia (parte CAT).** Una clase es el multiconjunto de pares $(x_i,y_i)\in\{0..3\}^2\setminus\{(0,0)\}$, es decir, el par $(x,y)$ salvo permutación de coordenadas y salvo coordenadas donde ambos valen $0$.

La enumeración recorre **todos** los multiconjuntos de los 15 pares posibles con:
- (G): $S(x)\in\{0..c\}$ y $S(y)\in\{c+2..c+6\}$;
- (B): $S(x)\in\{0..c-1\}$ y $S(y)=c+1$.

Se queda con los que cumplen Σ-CM: ninguna suma de subconjunto de $\delta=y-x$ cae estrictamente entre $0$ y $D=S(y)-S(x)$. El chequeo se hace con un bitset de sumas de subconjuntos.

No usa los atajos del autor: ni $y_j\ge2$ en coordenadas nuevas, ni $D\le3$, ni la enumeración por particiones.

**Resultado.**
- $c=6$: 75 clases (G) y 41 (B). Son **exactamente** las del registro: 0 faltan y 0 sobran.
- $c=7$: 108 clases (G) y 64 (B). Son **exactamente** las del registro.
- Controles estructurales:
  - en todas las clases $D\le3$;
  - en las coordenadas con $x_i=0$ vale $y_i\ge D$;
  - hay a lo sumo 7 coordenadas no nulas ($c=6$) y 8 ($c=7$).
- El mismo enumerador da 19 + 7 en $c=3$, que es lo revisado en `revision_c3.md`.
- **Control por fuerza bruta** en $\{0..3\}^n$ con $x$ no creciente, sin ningún atajo, con $n=c+1$ (7 y 8 coordenadas, el máximo que aparece): da **exactamente** las 75 + 41 clases ($c=6$) y las 108 + 64 ($c=7$).

**Por qué no depende de $n$.**
- Cada par distinto de $(0,0)$ aporta al menos 1 a $S(x)+S(y)\le 2c+6$. Entonces la cantidad de coordenadas no nulas está acotada, y la lista de multiconjuntos es finita y la misma para todo $n$.
- Las coordenadas $(0,0)$ son exactamente las genéricas de la búsqueda, que se tratan agregadas.
- Un par $(x,y)$ con más coordenadas en cero da la misma clase.
- Un $n$ menor que la cantidad de coordenadas de la clase sólo hace que la clase no ocurra.

**$f_2$ frente a $f_c$.** `exp77_nivel.py` arma el catálogo con `par_valido` antes de que `probar` fije $f_c$, es decir, con $f_2$. No importa, porque para un par el criterio de mejora no depende de $f$:
- un intercambio de bloque lleva las sumas $\{s_1,s_2\}$ a $\{s_1+\delta_I,\ s_2-\delta_I\}$;
- si queda estrictamente adentro, $\sum S^2$ baja estrictamente y $\sum f$ no sube, para toda $f$ convexa: hay mejora;
- si no, el par nuevo mayoriza al viejo (o es igual), y no hay mejora para ninguna $f$ convexa.

Entonces "sin mejora de par" equivale a Σ-CM para toda $f$ convexa, y el catálogo construido con $f_c$ es el mismo que con $f_2$. Mi catálogo no usa ninguna $f$ y coincide con el del autor.

## (b) Verificación exacta propia de todo el árbol

**Por clase (parte ARB),** con código propio:

1. **Presentes.** Cierre R4 de $\{x,y\}$ por intercambios neutros. Hay contradicción si aparece una mejora o un producto con suma fuera de $[\max(S(y)-3,S(x)),\ \min(S(x)+3,S(y))]$, o si hay una mejora entre 3 o 4 presentes.
2. **Tipos permitidos $T$.**
   - **R1:** muere el tipo con una mejora de par contra un presente. Se usa el test de par por bitset, que en el control coincide con la fuerza bruta.
   - **R2:** muere el tipo con una mejora de trío con dos presentes. Se usa una DP propia sobre vectores de sumas, con estados ordenados por simetría, también controlada contra fuerza bruta.
   - **R3:** punto fijo con los productos de intercambios neutros con un presente. Las genéricas se agrupan por valor y se compara con la enumeración directa de bloques.
3. **Comparación con el registro.** En las **288 clases**, la cantidad de presentes y $|T|$ coinciden con la cabecera del registro.
4. **Nodos internos.** Para cada uno, $(E, I)$:
   - la ruta coincide con $E$;
   - $I\cap E=\emptyset$, e $I\subseteq T\setminus$presentes;
   - $I$ es incompatible según **mi** R5 (∃ presentes, con a lo sumo $5-|I|$, ∀ ubicaciones de las genéricas por *restricted growth strings*: hay mejora);
   - cada hijo $E\cup\{t\}$, con $t\in I$, está registrado como hoja o como nodo interno.

   Como $t\notin E$, las exclusiones crecen estrictamente y el árbol está bien fundado. La raíz $E=\emptyset$ está registrada.
5. **Hojas.**
   - Se calcula vivos$(T,E)$ con **mi** R3 propagada.
   - $\lambda\ge0$ y tiene longitud $3K+4$.
   - Toda columna sobre vivos es $\le0$, los presentes están en vivos, y $\sum$ col(presentes) $<0$, todo en `Fraction`.
   - Las columnas son: las especiales con $v=0,1,2$; las genéricas agregadas sólo con $v=1,2$, lo que da la uniformidad en $n$; y $\nu(S-c)$, $\nu'(c+1-S)$.

**Resultados.**

| | clases | hojas verificadas | nodos internos verificados | fallas | tiempo |
|---|---|---|---|---|---|
| $c=6$ | 116 | 590 / 590 | 508 / 508 | 0 | 1042 s |
| $c=7$ | 172 | 714 / 714 | 575 / 575 | 0 | 2418 s |

**Clases con árbol** (las demás cierran en la raíz con una hoja):

| $c$ | Clase | $x$ | $y$ | Hojas | Nodos internos | Incompatibles distintos | Profundidad |
|---|---|---|---|---|---|---|---|
| 6 | B20 | (2,2,1) | (2,2,3) | 9 | 8 | 7 | 7 |
| 6 | B37 | (3,1,1) | (3,3,1) | 90 | 97 | 28 | 10 |
| 6 | B40 | (3,2,0) | (3,2,2) | 62 | 62 | 31 | 11 |
| 6 | G66 | (3,2,1,0) | (3,2,1,2) | 9 | 8 | 6 | 6 |
| 6 | G68 | (3,2,1) | (3,2,3) | 40 | 45 | 26 | 8 |
| 6 | G73 | (3,3,0) | (3,3,2) | 270 | 288 | 76 | 15 |
| 7 | B58 | (3,2,1,0) | (3,2,1,2) | 14 | 13 | 12 | 6 |
| 7 | B59 | (3,2,1) | (3,2,3) | 40 | 43 | 23 | 9 |
| 7 | B63 | (3,3,0) | (3,3,2) | 310 | 320 | 77 | 15 |
| 7 | G107 | (3,3,1) | (3,3,3) | 182 | 199 | 66 | 12 |

**Controles de que el verificador no es vacío (parte MUT).** Se hicieron en las 3 clases con más nodos internos de cada nivel:
- se adulteró cada $\lambda$, poniendo en 0 su entrada más grande, y se rechazaron **todas** las hojas: 270, 90, 62, 310, 182 y 40;
- verificados sobre $T$ completo, sin las exclusiones de rama, **todos** los certificados fallan. Las exclusiones y la R3 propagada son imprescindibles, como ya se había visto en $c=4,5$;
- de 40 pares al azar del mismo $T$ que el autor no eligió, entre 24 y 29 **no** son incompatibles según mi R5, así que la confirmación de los elegidos no es trivial.

**exp80 (parte X80, control).** Comparé la `hay_mejora` acelerada y la original contra mi referencia, con $f_c$ fijado y la caché vacía:
- 4000 casos por nivel, hasta 5 puntos, contra fuerza bruta (hasta 4 puntos) o contra mi DP (5 puntos);
- 0 discrepancias en $c=6$ y en $c=7$.

El argumento de simetría de exp80 es el mismo que usa mi DP, y es correcto: el conjunto de vectores de sumas alcanzables es cerrado por permutación de los puntos y el criterio es simétrico. Para estos dos niveles, de todos modos, la aceptación **no** depende de exp80.

## (c) Multiplicadores de media y cierre

**Multiplicadores.**
- La familia cumple $\mu\in[c,c+1)$, así que valen $\sum_t\pi_t(S(t)-c)\ge0$ y $\sum_t\pi_t(c+1-S(t))\ge0$, y cualquier combinación con $\nu,\nu'\ge0$ es una desigualdad válida.
- La media entra sólo agregada, así que no depende de $n$.
- Uso real en los registros:
  - $c=6$: 25 hojas con $\nu>0$ y 59 con $\nu'>0$, de 590;
  - $c=7$: 25 con $\nu>0$ y 12 con $\nu'>0$, de 714.
- Una hoja que usa $\mu\le c+1$ es válida, porque $\mu<c+1$.
- El primal, que sólo guía la ramificación, usa las mismas cotas y no afecta la validez.

**Cierre (G)+(B) ⇒ $S\in\{c,c+1\}$.** Sean $x$ e $y$ los puntos de suma mínima y máxima de supp$(\bar\pi)$.
- Si hubiera puntos con $S\le c$ y con $S\ge c+2$, $(x,y)$ cumpliría $S(x)\le c$, $S(y)\ge c+2$ y la Σ-CM. Estaría en el catálogo (G), y su árbol lo refuta.
- Como $\mu<c+1$, hay un punto con $S\le c$, así que $S\le c+1$ en todo el soporte.
- Si hubiera un punto con $S\le c-1$, entonces, como $\mu\ge c$, tiene que haber uno con $S=c+1$. Así $S(x)\le c-1$ y $S(y)=c+1$, que es una clase (B), también refutada.
- Por lo tanto $S\in\{c,c+1\}$ en supp$(\bar\pi)$, y por inclusión de soportes en todo óptimo.
- La minimalidad convexa sale de que la ley es entera y de dos puntos consecutivos. **Correcto.**
- El rango de sumas de la búsqueda, $[\max(S(y)-3,S(x)),\ \min(S(x)+3,S(y))]$, es el que da la Σ-CM frente a los extremos. Verifiqué que las 288 cabeceras usan ese rango, porque mis $|T|$ coinciden.

## (d) $\mathcal N_7$ y $\mu\in[7,7.5)$

- El Teorema R usa $\mathcal N_7$ sólo para $\mu\in[7,7.5)$ (`revision_niveles.md`).
- La búsqueda de $c=7$ supone $\mu\in[7,8]$ (multiplicadores con $7$ y $8$) y prueba $\mathcal N_7$ para todo $\mu\in[7,8)$. Es **más** de lo necesario, y la hipótesis se usa en la dirección correcta: $\mu<7.5$ implica $\mu\le8$, que es lo que usan las 12 hojas con $\nu'>0$.
- Ninguna clase ni hoja usa $\mu<7.5$. No hacía falta, y no hay ninguna inconsistencia.
- El catálogo de $c=7$ no depende de $\mu$: (G) y (B) se definen por las sumas extremas. El cierre usa sólo $\mu<8$ y $\mu\ge7$, que valen en $[7,7.5)$.
- **Consistente.**
- Una observación menor: restringir la búsqueda a $\mu\le7.5$ habría dado desigualdades más fuertes, pero no hace falta.

## (e) sha256 de los registros usados

| Archivo | sha256 | ¿Coincide con `exp83_registros_sha256.txt`? |
|---|---|---|
| `exp77_c6_registro_exp83.txt` (texto) | `3b7c6160f9881c1238f367e5ab46d0808f30eb4017f1f78108647a208ab18ab5` | sí |
| `exp77_c6_registro_exp83.txt.gz` | `b5e5de9469a4a8cdfac2ef4f3ef2817edcb104773dae3f26b76ef6cf81e3653e` | sí |
| `exp77_c7_registro_exp83.txt` (texto) | `9634f79cb7cf0fc2392ee30aa77a80f6ffcbf0d56f429eb1fea8502abfb839ca` | sí |
| `exp77_c7_registro_exp83.txt.gz` | `67c166d572845bc3847f3fb6ad4542b122d9d70b4ef03a6ed87eefcabdd3309c` | sí |
| `exp83_nivel_c6.txt` | `84b156d01497ad762624397215ea780f98d9605a0f7abaecd9ac4ceaeb78d9e3` | sí |
| `exp83_nivel_c7.txt` | `aafbd16b1050b83c638f9b05ea3431045d6a865178df86d6f1537e89c83354fc` | sí |

- La corrida ARB de $c=6$ leyó el `.txt`. Antes comprobé con `cmp` que el `.gz` descomprimido es idéntico byte a byte.
- Durante la revisión, los `.txt` desaparecieron del árbol de trabajo. No estaban versionados, y alguien los borró. La corrida de $c=7$ y las partes finales leen el `.gz` versionado.

## Observaciones (no impiden aceptar)

1. **`teorema_niveles.md` l. 59 y `teorema_L3.md` l. 47.** Dicen "el catálogo es el mismo para todo $c$" o "no depende de $c$". El catálogo **sí** depende de $c$, por los rangos de sumas: 26, 47, 75, 116 y 172 clases. Lo que no depende de nada es el filtro `par_valido` respecto de $f$ ($f_2$ o $f_c$). Conviene escribir "no depende de $f$".
2. **El control de `exp80_rapido.control()`** mezcla $c=3..7$ con la misma caché, y la clave de caché no incluye $c$. En general la respuesta de "hay mejora" con más de 2 puntos puede depender de $c$. Es un defecto del control, no de las corridas: en `exp77_nivel.py` cada proceso corre un solo $c$. Mi control X80, con caché vacía y $c$ fijo, da 0 discrepancias. Sugerencia: incluir $c$ en la clave, o vaciar la caché al cambiar $f$.
3. **`exp84` no terminó en $c=6,7$.** `teorema_niveles.md` debería decir que la verificación completa de estos niveles es la de esta revisión, hecha con código independiente que no usa `hay_mejora`, y no `exp84`.
4. **Registros.** Mantener sólo los `.gz` versionados (ya están) y aclarar en `exp83_registros_sha256.txt` que los `.txt` no se conservan.

## Cómo reproducir
```
python revision_niveles_6_7.py 6 1 CTRL X80     # controles de las piezas propias y de exp80
python revision_niveles_6_7.py 6 1 SHA CAT      # sha256 y catálogo (multiconjuntos + fuerza bruta con n = c+1)
python revision_niveles_6_7.py 6 2 ARB          # árbol completo de c = 6 (~17 min con 2 procesos)
python revision_niveles_6_7.py 6 1 MUT          # controles de no vacuidad
python revision_niveles_6_7.py 7 2 SHA CAT ARB  # c = 7 (~40 min)
python revision_niveles_6_7.py 7 1 X80 MUT
```
