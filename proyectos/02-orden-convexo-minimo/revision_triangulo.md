# Revisión independiente — `triangulo_uniformes.md` (proyecto 02)

**Fecha:** 2026-12-03. **Objeto:** commit 48955d6, `triangulo_uniformes.md` y `experimentos/tri_*.py`.
**Quién:** revisión asistida por IA, hecha por un agente de IA independiente que no participó en el trabajo. El trabajo es de Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605).
**Material propio:** `experimentos/revision_triangulo.py` y su salida `experimentos/revision_triangulo_salida.txt`. El código es propio y no importa `tri_comun`: el LP usa un objetivo aleatorio y la eliminación exacta en `Fraction` también es propia. No se modificó ningún archivo existente.

## Veredicto

**Se acepta**, con dos correcciones de cita y una advertencia sobre la prueba publicada en arXiv. Todas las afirmaciones matemáticas del archivo son correctas. Los estados que declara son exactos:
- (A1) queda cerrado por cita;
- (A2) se reduce a dos bases;
- D_L para todo L sigue siendo conjetura.

| # | Afirmación | Veredicto |
|---|---|---|
| 1 | (T) = PRL, Prop. 15 | **Enunciado correcto y bien citado** (Prop. 15 en arXiv v3). La prueba de arXiv v3 es un esbozo con un error verificable en los pesos del caso 1, que se puede reparar. Mi verificación propia: 455/455 ternas con C ≤ 12, y n = 4, 5 en muestra, sin discrepancias |
| 2 | (T) impar ⟺ C ≤ A+B+1 | **Enunciado correcto.** Suficiencia correcta. La línea de necesidad está mal escrita: tal como está daría C ≤ A+B−1. Se arregla en una línea |
| 3 | (A1) de D_L para todo L | **Correcto.** El polígono vale automáticamente y el caso impar se resuelve agregando U_1. Lo que falta para D_L con L general es sólo (A2) |
| 4 | (N), m1, m2, Lema R, bases, estado | **Todo correcto.** Re-verifiqué una muestra de certificados (303 LPs) con 0 discrepancias. "D_L para todo L [C]" es exacto |

## 1. (T) y Perchet–Rigollet–Le Gouic

**Fuente.** e-print arXiv:2202.07318 (`blottoArxiv_v3.tex`, 01/06/2022), apéndice sobre el Blotto discreto.

**Transcripción exacta** (`prop:discretemix`):
> "Discrete random variables ${\sf Unif}\{0,\ldots,\ell_i\}$ are jointly mixable if and only if their continuous counterparts ${\sf Unif}[0,\ell_i]$ are jointly mixable and $\sum_i \ell_i$ is even."

**Convenciones del paper.**
- La uniforme es **en {0, …, ℓ_i}**, con ℓ_i + 1 puntos y empezando en 0. Coincide con el U_k de `triangulo_uniformes.md`.
- "Jointly mixable" está definido en la Definición de la §2 (línea 424 del TeX): "there exists a coupling … such that $\sum Z_i = \sum \E[Z_i]$ almost surely". Es decir, suma constante igual a la suma de las medias. Coincide con "JM con suma M".
- El paper no pide hipótesis sobre n: el caso n = 2 lo da como trivial. ℓ_i = 0 está permitido.
- La condición continua equivale a la desigualdad del polígono, max ℓ_i ≤ Σ_{j≠i} ℓ_j. Lo dice Wang–Wang, y también la propia Prop. `PR:JointMixability` del paper, con p_i = 1.

**Numeración.** Los entornos comparten un único contador: Prop 1 (l. 396), Remark 2, Def 3, Prop 4, Thm 5, Cor 6, Cor 7, Lem 8–10, Prop 11, Thm 12, Thm 13, Prop 14 (l. 1003), **Prop 15 (l. 1019)**. Así que "Prop. 15" es correcto para arXiv v3. No revisé la numeración de la versión de *Operations Research*.

**La prueba de arXiv v3 no está completa.** Leí entera la prueba de la Prop. 15. Su estructura es así:
- necesidad: polígono y paridad;
- reducción de n > 3 a n = 3, fusionando U_{ℓ1}, U_{ℓ2} en U_{ℓ1+ℓ2};
- inducción en ℓ₃ en tres casos, con bases explícitas para ℓ = 2, 4 y para (2,3,3), (2,4,4).

Problemas que encontré:
- **Caso 1 (ℓ₁ = ℓ₂ = ℓ₃ = ℓ ≥ 6): error de masa.** El texto da el resto como Y ~ Unif{1..ℓ} con peso (ℓ−5)/(ℓ+1). Con esos pesos, la masa total es 8/7 (ℓ = 6), 29/27 (ℓ = 8), 23/22 (ℓ = 10), etc., es decir **mayor que 1** (parte D del script).
  - El resto correcto es Unif{1..ℓ−1}, con peso (ℓ−1)(ℓ−6)/((ℓ−2)(ℓ+1)), que da total 1.
  - Ese resto es una terna de iguales de largo ℓ−2, par, así que la inducción sigue andando. El error se repara, pero es un error.
- **Caso 2.** Hay erratas de nombres: X^{3,−}_2 aparece repetido donde va X^{3,+}_2.
- **Caso 3.** El paréntesis final ("necessarily ℓ₂ = ℓ₃−1 and p₁ = 0") es confuso.
- **En los tres casos** la prueba no verifica que las piezas reproduzcan las marginales.
- **Reducción a n = 3.** Funciona si se fusionan los **dos menores**: con n ≥ 4, ℓ₁ + ℓ₂ ≤ ℓ₃ + ℓ₄, así que el polígono se conserva. El texto no lo dice explícitamente.

`triangulo_uniformes.md` es honesto ("no la verifiqué línea por línea; la versión publicada pasó referato"). Aun así, el rótulo "[D por cita]" descansa en una prueba de arXiv con un error demostrable.
- **Recomendación:** decirlo en el archivo, y chequear el apéndice de la versión publicada en OR, o escribir una prueba propia de (T).
- Mientras tanto, la verificación exacta cubre C ≤ 12, y por encima de eso el resultado depende de la cita.

**Verificación propia (parte T).** Recorrí las 455 ternas 0 ≤ A ≤ B ≤ C ≤ 12:
- caso par, sí: 140, todas con acoplamiento exacto certificado;
- caso par, no: 91;
- caso impar, sí: 154, todas certificadas;
- caso impar, no: 70.
- **0 discrepancias.** Coincide con los números de `tri_01`.

En los casos "no" la necesidad está probada a mano (abajo). La infactibilidad del LP es sólo un control.

**Prop. 15 con n = 4, 5 (parte P).** Muestra aleatoria con suma par: k ≤ 7 para n = 4 y k ≤ 5 para n = 5.

| n | polígono vale | polígono falla |
|---|---|---|
| 4 | 60, todas certificadas | 7, todas infactibles |
| 5 | 72, todas certificadas | 3, todas infactibles |

0 discrepancias.

**Otras citas.**
- **Error de atribución:** arXiv:2605.00816, *On the largest sum-free subset of the lattice cube*, es de **Keevash y Lim**, no de "Lepsveridze, Sun y sucesores". Keevash y Lim citan a Lepsveridze–Sun [LS23] por el método.
- El lema (`lem:1d-joint-mix`, "[PRL24, Proposition 15]") dice textualmente: "… jointly mixable if and only if r+s+t is even and r,s,t satisfy the triangle inequality". Lo cotejé en el TeX y la cita es fiel. Hay que corregir los autores en el `.md`.

## 2. (T) impar

**Suficiencia.** La terna (A+1, B, C) tiene suma par. El triángulo se cumple: C ≤ A+B+1 por hipótesis, y las otras dos desigualdades son triviales. Así hay un acoplamiento con X′ ~ U_{A+1} y suma m+½.
- La "fusión de Pólya inversa" parte X′ = X + E, con X ~ U_A, E ~ U_1, por pegado condicional.
- Eso existe: la ley de U_A ∗ U_1 no es U_{A+1}, pero sí hay un acoplamiento de (X, E) con X + E ~ U_{A+1}. Es el caso m1 con (p, q) = (1, A) y j = 0, por (T) par con la terna (1, A, A+1).
- Entonces S = m + ½ − E ∈ {m−½, m+½}. ✓

**Necesidad.** Con Z = C (probabilidad > 0) hace falta X + Y ∈ {m−½−C, m+½−C}, y alguno de los dos tiene que ser ≥ 0. Eso da m+½−C ≥ 0, es decir C ≤ A+B+1. ✓

El texto, en cambio, escribe "X+Y ≥ m−½−C = (A+B−C−1)/2 ≥ 0". Eso exigiría C ≤ A+B−1, y es falso: las ternas con C = A+B y C = A+B+1 son factibles y están certificadas. La cota correcta es X+Y ≥ 0 con X+Y = s − C para algún s ≤ m+½.

## 3. (A1) para todo L

Un vértice (A1) de P_c (Lema 2 de `DL.md`, revisado en `revision_DL.md`) es una tupla (U_{k_i}) con k_i ≤ L ≤ c ≤ m = Σk/2 ≤ c+1.

- **Polígono.** max k ≤ m = Σk/2 ⟺ max k ≤ Σ_{j≠i} k_j. ✓
- **m entero (Σk par).** Prop. 15 da S ≡ m. ✓
- **m = c + ½.** La familia (U_{k_i}, U_1) tiene suma par y cumple el polígono: max k ≤ Σ_{j≠i}k_j + 1, y 1 ≤ Σk porque Σk es impar. Entonces S + E ≡ m + ½ y S ∈ {c, c+1}. ✓ No hace falta ninguna fusión.
- **Con el Lema 1** (convexidad con pesos comunes), esto cubre **todos** los vértices (A1) para todo L y todo n. El Lema 3 (quitar pares) ya no se necesita para (A1).

**Lo que falta para D_L con L general** es exactamente:
1. los vértices (A2), que con (N) automática equivalen a (A2-gen), que por el Lema R equivale a (A2-3) más (A2-4*);
2. la dependencia de (T) en la cita, por la salvedad del §1.

Para cada L fijo, D_L sigue siendo una verificación finita (Lema 3 de `DL.md`), como la ya hecha para L ≤ 5.

## 4. (A2)

**(N) necesaria.** Para cada componente, el máximo ℓ tiene probabilidad > 0: para W es (1−λ)/(b+1). En ese evento las demás suman M − ℓ ≥ 0. El mínimo 0 también tiene probabilidad > 0 en todas, y en ese evento las demás suman M ≤ S − ℓ. ✓

**Integralidad.** 2M = Σk + a + (1−λ)d, así que t ∈ {1, …, d−1}. ✓

**(N) automática en D_L.** Se cumple M ≥ c ≥ L ≥ max ℓ. Además 2M < S, porque la media de W es < b/2, así que S − ℓ > 2M − ℓ ≥ M. ✓

**m1.** (p, q, C = p+q−2j) tiene suma 2(p+q−j), par, y cumple el triángulo para 0 ≤ j ≤ p. Así X + Y = j + (C − Z), con C − Z ~ U_C. El pegado condicional sobre el componente fusionado da S = M′ + j. ✓

**m2.** Se hace por ramas, con un indicador independiente. Con probabilidad λ se aplica m1 a (k, a); con probabilidad 1−λ, a (k, b). Hace falta j ≤ min(k, a) ≤ min(k, b).
- La marginal de U_k es U_k en las dos ramas.
- La de W es λU_a + (1−λ)U_b.
- El componente fusionado es j + (λU_{a+k−2j} + (1−λ)U_{b+k−2j}), con el mismo λ y el mismo d. ✓

**Lema R.**
- **El intervalo de j.** Rehice la derivación y es correcta:
  - C ≤ M−j ⟺ j ≥ p+q−M;
  - max_O ≤ M−j;
  - M−j ≤ S−2j−C ⟺ j ≥ M−Σ_O;
  - M−j ≤ S−2j−ℓ_i ⟺ j ≤ S−ℓ_i−M.
- **Las nueve comparaciones** entre cotas inferiores y superiores están bien. En particular:
  - M − Σ_O ≤ S − ℓ_i − M usa 2M < S;
  - p + q − M ≤ M − max_O usa Σk < 2M (porque t ≥ 1) cuando max_O es una uniforme, y p + q ≤ Σk/2 < M con n ≥ 4 cuando max_O = b.
- **El caso de 1 uniforme.** (N) obligaría a k = b = M, pero M < k/2 + b/2. ✓
- **El caso de 3 uniformes.** Sólo falla p + q + b ≤ 2M cuando b > k₃, lo que da la definición de (A2-4*). La equivalencia con k₃ + a + t < b es correcta.

**Chequeos combinatorios propios** (partes R y S, código propio):
- 103 143 familias (N) con 3 a 5 uniformes, k ≤ 8 y b ≤ 9. La fusión canónica (con cualquier j) **nunca falla con ≥ 4 uniformes**. Con 3 falla en 29, que son exactamente las 29 (A2-4*) del rango.
- Con k ≤ 10 y b ≤ 10 hay 49 familias (A2-4*), y las 49 **no admiten ninguna movida**: ni m1 sobre ningún par y ningún j, ni m2. Coincide con el `.md`.
- Con b ≤ 13 hay 216 familias (A2-4*). Coincide con `tri_05`.

**Certificados re-verificados** (parte A, LP con objetivo aleatorio y re-solución exacta propia):
- (A2-3): muestra de 260 de los casos A, B ≤ 8, b ≤ 7. Los 114 que cumplen (N) tienen acoplamiento exacto certificado. Los 146 que no la cumplen son infactibles.
- (A2-4*): los tres ejemplos del `.md` más 40 al azar de las 216. Los 43 están certificados:
  - (3,3,3; 0,5; M = 5; λ = 4/5): soporte 14;
  - (4,4,4; 0,7; 7; 5/7): soporte 17;
  - (5,5,5; 2,9; 9; 6/7): soporte 22.
- 0 discrepancias.

**Estado.** "D_L para todo L [C], equivale a las dos bases" es exacto. Se agrega una salvedad: (T) por encima de C = 12 descansa en la Prop. 15, cuya prueba de arXiv tiene el error del §1.

## Correcciones pedidas
1. **§2 (atribución).** arXiv:2605.00816 es de Keevash y Lim; Lepsveridze–Sun es la fuente del método que ellos usan.
2. **§1/§2 (prueba de PRL).** Decir que la prueba de arXiv v3 de la Prop. 15 tiene un error de masa en el caso 1 (reparable: el resto es Unif{1..ℓ−1}) y erratas en los casos 2 y 3. Antes de rotular (T) como [D por cita] en una nota, chequear el apéndice de la versión publicada en OR, o escribir una prueba propia.
3. **§1, (T) impar, necesidad.** La línea tal como está es incorrecta: daría C ≤ A+B−1. Reemplazarla por: "con Z = C, X + Y = s − C para algún s ∈ {m−½, m+½}, así que m+½ ≥ C, es decir C ≤ A+B+1".
4. **§3** (opcional). Decir que el Lema 3 de `DL.md` ya no hace falta para (A1), y que la reducción de n > 3 a n = 3 de PRL funciona fusionando los dos menores.
