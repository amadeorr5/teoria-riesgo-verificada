# Revisión independiente: niveles $c=4$ y $c=5$ ($\mathcal N_4$, $\mathcal N_5$)

**Fecha:** 2026-12-03. **Autor del trabajo revisado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). La revisión es asistida por IA, a pedido de Amadeo; el revisor es un agente de IA independiente del que hizo la búsqueda.

**Objeto:**
- `teorema_niveles.md` (commits 1d3222a y 5721f6b) y `teorema_L3.md`;
- `experimentos/exp77_nivel.py`, `exp80_rapido.py` y `exp83_peso.py`;
- los registros `exp77_c4_registro_exp83.txt.gz` y `exp77_c5_registro_exp83.txt.gz` (commit 79ae3e1).

Los niveles $c=6,7$ los revisa otra persona.

**Código propio:** `experimentos/revision_niveles_4_5.py`. Reutiliza sólo código de mis revisiones anteriores: de `revision_c3.py`, las mejoras por DP, los tipos, R1–R4, R5 con ubicaciones y el cierre de presentes; de `revision_niveles.py`, el certificado con multiplicadores de media para $c$ general. El código del autor se importa en dos lugares, ambos marcados:
- (A) su catálogo, sólo para compararlo;
- (H) su `hay_mejora`, la original y la acelerada, que es lo que se controla.

**Salidas:** `experimentos/revision_niveles_4_5_c4_log.txt` y `..._c5_log.txt`, con 2 procesos como máximo.

## Veredicto

| Nivel | Catálogo | Árbol (todas las hojas y todos los nodos internos) | Veredicto |
|---|---|---|---|
| $c=4$ | 32 G + 15 B, igual al propio por fuerza bruta | 34 908 hojas Farkas verificadas en $\mathbb Q$; 36 344 nodos internos con incompatible propio; G20 completo; ninguna ABIERTA | **Aceptado como probado (asistido por computadora)** |
| $c=5$ | 48 G + 27 B, igual al propio por fuerza bruta | 17 701 hojas; 18 466 nodos internos; B17 completo; ninguna ABIERTA | **Aceptado como probado (asistido por computadora)** |

Nada impide aceptar los dos niveles. Lo que sigue en "Observaciones" son cuestiones de presentación, no de fondo. El veredicto depende de piezas que ya pasaron revisión, y no de piezas nuevas:
- la abstracción por tipos, R1–R4, R5 y el Lema C (`revision_c3.md`, `revision_K3.md`);
- la R3 propagada a las exclusiones de rama (`revision_niveles.md`).

Esta última **es imprescindible**. El control negativo N muestra que, sin ella, 152/222 ($c=4$) y 145/216 ($c=5$) de las hojas probadas dejan de cerrar con su certificado.

Esas piezas se probaron para $c=3$, pero sus pruebas usan sólo la convexidad de $f_c$ y la convexidad estricta de $S^2$. Pasan sin cambios a $f_c=(s-c)_+$; las releí con esa sustitución y no encontré ningún paso que use $c=3$.

## (a) El catálogo de clases

**Fuerza bruta propia (parte A).** Recorre todos los pares $(x,y)\in\{0..3\}^n$ con $x$ no creciente, lo que no pierde generalidad porque basta permutar las coordenadas del par. Filtra **sólo** por la Σ-CM del par: ningún subconjunto de coordenadas tiene suma de $\delta$ estrictamente entre $0$ y $D$. Los rangos de sumas son:
- (G): $S(x)\le c$ y $S(y)\ge c+2$;
- (B): $S(x)\le c-1$ y $S(y)=c+1$.

No usa los atajos del autor: ni $y_j\ge2$ en coordenadas nuevas, ni $D\le3$.

| | $n\le$ | clases acumuladas por $n=1,2,\dots$ | final | autor |
|---|---|---|---|---|
| c=4 (G) | 8 | 0, 2, 15, 27, 32, 32, 32, 32 | 32 | 32, mismas |
| c=4 (B) | 8 | 0, 4, 12, 15, 15, … | 15 | 15, mismas |
| c=5 (G) | 9 | 0, 0, 9, 29, 43, 48, 48, 48, 48 | 48 | 48, mismas |
| c=5 (B) | 9 | 0, 2, 13, 23, 27, … | 27 | 27, mismas |

Las clases de las cabeceras del registro exp83 son exactamente ese catálogo: 47 y 75 clases.

**Por qué no aparecen clases nuevas con $n$ mayor.** En la forma canónica no cuentan las coordenadas con $(x_j,y_j)=(0,0)$. Del resto:
- $|J_x|\le S(x)\le c$;
- en $J'=\{x_j=0<y_j\}$, la Σ-CM da $y_j\ge D\ge2$ y $D\le3$;
- por lo tanto $\sum_{J'}y_j\le S(y)\le c+3$ y $|J'|\le\lfloor(c+3)/2\rfloor$.

Una clase tiene entonces a lo sumo $c+\lfloor(c+3)/2\rfloor$ coordenadas no nulas: 7 para $c=4$ y 9 para $c=5$. La fuerza bruta llega a esas cotas (y a una más en $c=4$), así que es exhaustiva para todo $n$. Además, todas las clases encontradas cumplen $2\le D\le3$, $y_j\ge D$ si $x_j=0$, $|J_x|\le c$ y la cota de coordenadas (chequeo explícito).

**El detalle $f_2$ / $f_c$.** Para dos puntos, un intercambio de bloque lleva las sumas a $(S(x)+a,\,S(y)-a)$ con $a=\sum_I\delta_i$:
- si $0<a<D$, $\sum S^2$ baja estrictamente y $\sum f$ no sube, para **toda** $f$ convexa: es una mejora;
- si $a\le0$ o $a\ge D$, el intercambio separa o deja igual, y no mejora para ninguna $f$ convexa.

Así, `par_valido` con cualquier $f$ convexa es exactamente la Σ-CM del par. El catálogo no depende de $c$ salvo por los rangos, y no importa que exp77 lo arme con $f_2$. Mi fuerza bruta no usa ninguna $f$ y coincide con el catálogo del autor, lo que lo confirma.

**Rangos y cotas de la búsqueda.** En (G), con $x$ e $y$ de suma mínima y máxima del soporte, vale $S(x)\le c$ y $S(y)\ge c+2$. En (B), con todo $S\le c+1$, se toma $x$ de suma mínima e $y$ con $S=c+1$, que es entonces la máxima. Las cotas del soporte son:
- `SMIN` $=\max(S(y)-3,S(x))$;
- `SMAX` $=\min(S(x)+3,S(y))$.

Salen de los extremos y de la Σ-CM frente a $x$ y frente a $y$ (Lema 2 con $f_c$). En (B), `SMAX` $\le c+1$. El catálogo del autor cubre $S(x)$ en todo $0..c$, más de lo necesario, lo cual es inofensivo.

## (b) Motor exp83 y `hay_mejora` acelerada (exp80)

**La aceleración es una equivalencia exacta.** El argumento tiene tres partes.
1. `hay_mejora` original depende sólo del vector de sumas $S$ y del multiconjunto de columnas. Las columnas constantes suman lo mismo a cada punto en cualquier reordenamiento, y el orden de las columnas no importa porque la suma conmuta. La clave de la memo es $(S,$ columnas no constantes ordenadas$)$, y la base se reconstruye de $S$ y esas columnas.
2. El conjunto de vectores de sumas alcanzables es cerrado por permutar los puntos: se aplica la misma permutación a todas las columnas.
3. `mejora_o_neutro(S, e)` es simétrica en $e$, y por eso basta un representante ordenado por órbita.

Control (parte H):
- 6000 estados al azar, con $c\in\{3..7\}$, $k\le5$ puntos y $d\le6$ columnas, de los que 3448 tienen mejora: acelerada = original = DP propia, 0 discrepancias;
- 2000 pares (estado, mismo estado con puntos y columnas permutados), cruzando acelerada y original para que pegue en la memo: 0 discrepancias.

**Regla de elección de exp83 (mayor peso primal mínimo).** Sólo afecta al orden de exploración. La corrección del árbol no depende de cómo se eligió el conjunto, porque se verificó el árbol registrado con reglas propias (parte X):
- cada nodo interno ramifica sobre un $S$ de 2 o 3 tipos, disjunto de sus exclusiones, contenido en $T$ menos los presentes, e incompatible según la R5 propia;
- cada hijo $E\cup\{t\}$ está registrado;
- no hay nodos huérfanos ni repetidos.

El peso primal se calcula en punto flotante, pero sólo ordena candidatos. La memo `VISTOS` se indexa por el conjunto de exclusiones, y `vivos` depende sólo de ese conjunto, así que un acierto de memo es válido.

## (c) Re-verificación exacta: todas las hojas y todos los nodos internos

En cada una de las 47 + 75 clases (parte X) se comprobó lo siguiente.
- **Raíz.** Los presentes (cierre R4 propio) y $|T|$ (R1–R3 propias) coinciden con la cabecera en todas las clases.
- **Hojas.** El certificado de Farkas se verifica en $\mathbb Q$ sobre vivos($T$, excl), con la R3 propagada propia: $\lambda\ge0$, toda columna viva $\le0$ y la suma sobre los presentes $<0$.
- **Nodos internos.** Su conjunto es incompatible con la R5 propia, con hasta 5 puntos.
- **Conteos y estado.** Los conteos de la cabecera coinciden y todas las cabeceras dicen CERRADA. Hay 0 hojas ABIERTA y 0 hojas "presente excluido": todas son Farkas exacto.

| | hojas | nodos internos | incompatibles distintos | tiempo |
|---|---|---|---|---|
| $c=4$, total | 34 908 / 34 908 | 36 344 / 36 344 | | 123 s |
| $c=4$, G20 (completo) | 32 201 | 33 396 | 403 | 76 s |
| $c=4$, G31 | 1 224 | 1 403 | 83 | 2 s |
| $c=5$, total | 17 701 / 17 701 | 18 466 / 18 466 | | 221 s |
| $c=5$, B17 (completo) | 16 262 | 16 981 | 443 | 89 s |

No hizo falta muestrear: se verificó todo.

**Controles negativos (parte N).** Sirven para ver que el verificador no acepta cualquier cosa.
- Certificados alterados, con un multiplicador no nulo puesto en 0: rechazados 300/300 en $c=4$ y 295/295 en $c=5$.
- El mismo certificado sobre $T\setminus$excl sin R3 propagada: rechazado en 152/222 y 145/216 de las hojas donde la propagación cambia algo.
- Pares de tipos al azar: R5 propia los declara compatibles en 53/60 y 50/60.

## (d) Multiplicadores de media y cierre del nivel

**Multiplicadores de media.** Los dos últimos multiplicadores codifican $\sum_t w_t(S_t-c)\ge0$ y $\sum_tw_t(c+1-S_t)\ge0$, es decir $c\le ES\le c+1$. Es válido porque la media de $S$ bajo $\bar\pi$ es exactamente $\mu\in[c,c+1)$ (`M.MEDIA` $=c$, `M.MEDIA_SUP` $=c+1$). Los usan 512 hojas de $c=4$ (ninguna de G20) y 4380 de $c=5$, verificadas con ese signo.

**Cierre (G) + (B) ⇒ $S\in\{c,c+1\}$.** Sea $\mu\in[c,c+1)$.
- Si el soporte de $\bar\pi$ tiene un punto con $S\ge c+2$, entonces por (G) no tiene puntos con $S\le c$. Todo $S\ge c+1$ y hay masa en $S\ge c+2$, así que $ES>c+1>\mu$: absurdo. Luego $S\le c+1$ en todo el soporte.
- Si hay un punto con $S\le c-1$, entonces por (B) no hay puntos con $S=c+1$. Todo $S\le c$ y hay masa en $S\le c-1$, así que $ES<c\le\mu$: absurdo.

Queda $S\in\{c,c+1\}$ en $\mathrm{supp}\,\bar\pi$. Como $\bar\pi$ está en el interior relativo de la cara óptima, todo óptimo tiene soporte contenido en el suyo y cumple lo mismo. La minimalidad sale de que toda variable entera de media $\mu$ domina en orden convexo a la ley de dos enteros consecutivos con esa media. El argumento es correcto.

## (e) sha256 usados

Los valores coinciden con `exp83_registros_sha256.txt`.

| archivo | sha256 |
|---|---|
| `exp77_c4_registro_exp83.txt` (texto; contenido del .gz, porque el .txt ya no está en disco) | `65b843b53e8bce15f32649d7356e9addf3ce8e5a4dead3b852fd32428918abab` |
| `exp77_c4_registro_exp83.txt.gz` | `dde0f4a95bb950ab0cc53c9db74252b65e4a2b8b9873e724955df277df487422` |
| `exp83_nivel_c4.txt` | `c817da8b0d1e26b25e067103739c3f11b666837493ed8571af8c9d2daeb0bb41` |
| `exp77_c5_registro_exp83.txt` (texto, hasheado antes de que se borrara) | `ffb99a52f30b8fc66a7039e989ebdf6cfe23560a6f5e3262f7fc23e1dd0277d3` |
| `exp77_c5_registro_exp83.txt.gz` | `4eae49db4939682a0eefef08fe034b29215359c39eb97e1a52212c160881ae74` |
| `exp83_nivel_c5.txt` | `865fabf85a4eaf27806ed06826303d67741d8d6b3d335790b80b43d697c6bb30` |

La verificación de $c=5$ (parte X) leyó el .gz.

## Observaciones (no bloquean)

1. Durante la revisión, los registros en texto `exp77_c*_registro_exp83.txt` se borraron del disco y quedaron sólo los .gz. `exp83_registros_sha256.txt` sigue listando el hash del texto. Conviene aclararle al lector que ese hash es el del contenido descomprimido.
2. `teorema_niveles.md` habla de "844 / 728" conjuntos re-verificados con la original para $c=4,5$, y exp82 de 491 / 476 para G20 / B17. En los árboles exp83 que revisé hay 403 (G20) y 443 (B17) incompatibles distintos. No es una contradicción, porque los números vienen de corridas y conteos distintos, pero conviene decir a qué corrida corresponde cada número.
3. Conviene escribir en `teorema_niveles.md` que el catálogo no depende de $f$ (argumento de (a)), en lugar de "comprobé que con $f_2$ y $f_c$ salen iguales".
4. Conviene hacer explícito, en el texto, que R1–R5, el Lema C y la R3 propagada, revisados para $c=3$, sólo usan la convexidad de $f_c$.

## Correcciones requeridas

Ninguna para aceptar $\mathcal N_4$ y $\mathcal N_5$. Las observaciones 1–4 son de redacción.
