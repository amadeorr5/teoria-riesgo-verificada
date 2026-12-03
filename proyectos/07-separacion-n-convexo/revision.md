# Revisión independiente — R13 (Proyecto 07), 2026-12-02

Revisión adversarial de `TEOREMA.md`, `README.md` y `lean/Contraejemplo.lean`. No usé los scripts ni los JSON del autor. Mi verificación está en `experimentos/revision.py`: los datos se copiaron a mano de `TEOREMA.md` y todo se calcula en aritmética exacta con sympy, salvo el LP de la parte E.

**Veredicto global: el contraejemplo es correcto.** Para n = 4 la Conjetura 5.1 de Su–Guan–Zou–Hu, tal como está enunciada en arXiv:2610.37025v1, es falsa con el par (X, Y) dado. No encontré errores de fondo, sólo observaciones menores (§6).

## 1. Definiciones y enunciado del paper (arXiv:2610.37025v1, bajado el 2026-12-02)

Releí el PDF: sección 2.2 y sección 5.
- **Def. 2.1:** para X, Y ∈ L^{n−1} y n ≥ 2, X ≤_{n-wcx} Y si E X^k = E Y^k para k = 1,…,n−2 y F̄_X^{[n]}(x) ≤ F̄_Y^{[n]}(x) para todo x ∈ ℝ. Equivalentemente, E(X−x)₊^{n−1} ≤ E(Y−x)₊^{n−1} para todo x.
  - Se define con colas integradas, no con funciones test. La caracterización por utilidades viene después, enunciada sin prueba.
  - La desigualdad va en el sentido "X debajo de Y".
- **Def. 2.2:** X ≤_{n-cx} Y si X ≤_{n-wcx} Y y además E X^{n−1} = E Y^{n−1}.
- **Conj. 5.1:** para X, Y ∈ L^{n−1} y n > 2, X ≤_{n-wcx} Y si y sólo si existe Z ∈ L^{n−1} con X ≤_{(n−1)-cx} Z ≤_{n-cx} Y.
  - Z es cualquier variable aleatoria real con momento de orden n−1 finito. L^r se toma sobre un espacio atómico-libre, así que cualquier ley en ℝ con ese momento sirve. No hay restricción de signo ni de soporte.
- Para n = 4 la cadena exige:
  - E Z^k = E X^k para k = 1, 2;
  - E(X−t)₊² ≤ E(Z−t)₊² para todo t;
  - E Z^k = E Y^k para k = 1, 2, 3;
  - E(Z−t)₊³ ≤ E(Y−t)₊³ para todo t.

**Veredicto:** `TEOREMA.md` l. 7–11 y `README.md` l. 83–86 transcriben bien las definiciones y la conjetura. Las direcciones, los momentos y el dominio de Z son los del paper. El contraejemplo contradice la dirección "⇒" de la conjetura tal como está escrita.

**Extra (README l. 114 / TEOREMA l. 74, "a verificar"):** el paper define la (n,m)-CX con F̄^{[n]} ≤ y momentos 1..m. Entonces:
- (3,2)-CX = 3-cx y (4,3)-CX = 4-cx;
- la Conj. 5.2(1) con (n,m) = (4,2) y la 5.2(2) con (n,k,m) = (4,3,2) son literalmente la 5.1 con n = 4.

El mismo par refuta también esos casos de la Conj. 5.2. **Verificado.**

## 2. Verificación exacta (`revision.py`, partes A–D)

| Afirmación | Dónde | Veredicto |
|---|---|---|
| E X = E Y = 53/20, E X² = E Y² = 837/100, E X³ = 2899/100 < E Y³ = 2923/100 | TEOREMA l. 31; Lean `momentos` l. 28–33 | **Correcto.** Las masas suman 1 y son ≥ 0. |
| d(t) = E(Y−t)₊³ − E(X−t)₊³ ≥ 0 para todo t real | TEOREMA l. 32–37 | **Correcto.** Lo verifiqué con el polinomio exacto en cada trozo (−∞,0], [0,1], …, [5,∞) y el mínimo exacto (puntos críticos con `real_roots`), sin grilla. Mínimos: 6/25; 9/50; 5097/42050 − 222√74/21025 ≈ 0,03038; 3/80; 31/400; 0 (en t = 5); 0. Coinciden con l. 35. En [4,5], d(t) = (31/400)(5−t)³. |
| Ψ ≤ 0 en todo ℝ | TEOREMA l. 46–50; Lean `psi_nopos` l. 111–224 | **Correcto.** Calculé el máximo exacto por trozos con quiebres en 51/50, 5/2, 3 y 5. sup Ψ ≈ −0,001924 (en [3,5]). Los máximos de los otros trozos: −0,00756, −0,00456, −0,02106 y −0,46295. No hay tangencia en 0, así que hay margen. |
| Cota E Ψ(Z) ≥ 1467/2000000 | TEOREMA l. 51–58 | **Correcto.** Los cuatro ingredientes valen E poly(Y) = −67169/100000, E(X−5/2)₊² = 343/400, E(X−3)₊² = 19/50, E(t₁−Y)₊³ = 111/50000000 y E(Y−5)₊³ = 0. Con ellos la cota da exactamente 1467/2000000. |
| Signos de cada término | TEOREMA l. 52–55 | **Correctos.** Detalle en la lista de abajo. |
| Lema 2: Z ≤_{4-cx} Y ⇒ E(t−Z)₊³ ≤ E(t−Y)₊³ | TEOREMA l. 41–42 | **Correcto.** Detalle abajo. |
| Z ∈ [1,5] c.s. | TEOREMA l. 44 | **Correcto.** E(1−Y)₊³ = 0 y E(Y−5)₊³ = 0. |
| "Lectura del certificado": alcanzan los momentos, el orden 3-cx en 5/2 y en 3, y Z ∈ [1,5] | TEOREMA l. 61 | **Correcto.** Sin los términos κ, Ψ₀ tiene máximo ≈ −0,001924 < 0 en [1,5], y la cota da 2799/2000000 > 0. |

Signos de la cota:
- **ℓ:** los momentos 1–3 de Z son los de Y. Para k = 1, 2 sale de 3-cx y wcx; para k = 3, de 4-cx. Ese término es una igualdad, así que el signo de ℓ no importa.
- **m₁, m₂ > 0:** multiplican E(Z−t)₊², y X ≤_{3-cx} Z da E(Z−t)₊² ≥ E(X−t)₊². Es una cota inferior en el sentido correcto.
- **κ₁, κ₂ > 0, con signo −:** multiplican E(t₁−Z)₊³ ≤ E(t₁−Y)₊³ (Lema 2) y E(Z−5)₊³ ≤ E(Y−5)₊³ = 0 (definición de 4-cx). Al restarlas, dan una cota inferior. Correcto.

Prueba del Lema 2:
- La identidad (t−z)₊³ = (z−t)₊³ − (z−t)³ vale en ambos casos. Si z ≥ t, los dos lados son 0. Si z < t, los dos lados son (t−z)³.
- Al tomar esperanza, E(Z−t)³ = E(Y−t)³, porque los momentos 1–3 coinciden: es justo donde se usa la igualdad del momento 3 que distingue 4-cx de 4-wcx. Además E(Z−t)₊³ ≤ E(Y−t)₊³.
- La integrabilidad la da Z ∈ L³.
- El Lean no usa la cola izquierda: `psi_eq` (l. 271–275) reescribe Ψ con (z−51/50)₊³ vía `pp_refl3` y aplica h4cx en t = 51/50 directamente. Comprobé que la reescritura es exacta y que SY(51/50) = 541388711/50000000.

## 3. LP independiente en grilla (`revision.py`, parte E)

Planteé el LP de existencia de Z:
- ley de Z sobre una grilla de [−1,7] (no impuse [1,5] a priori);
- momentos 1–3 iguales a los de Y;
- E(Z−t)₊² ≥ E(X−t)₊² y E(Z−t)₊³ ≤ E(Y−t)₊³ en una grilla de t ∈ [−1,7];
- objetivo: minimizar la violación máxima s ≥ 0, resuelto con HiGHS.

| Grilla de Z | Grilla de t | Violación mínima |
|---|---|---|
| 81 puntos | 81 puntos | 1,93·10⁻³ |
| 401 puntos | 401 puntos | 1,73·10⁻³ |
| 1601 puntos | 801 puntos | 1,73·10⁻³ |

La violación mínima es estable y no tiende a 0 al refinar la grilla. Eso corrobora la infactibilidad (no es una prueba; la prueba es el certificado). Controles:
- sin el bloque 3-cx, el LP es factible (Z = Y);
- sin el bloque 4-cx, también es factible.

Los dos bloques son necesarios. Además, en t = 2, 5/2 y 3 se cumple E(Y−t)₊² < E(X−t)₊², así que X no es ≤_{3-cx} Y y el candidato trivial Z = Y queda descartado. Es coherente con el teorema.

## 4. Lean

- `lake env lean proyectos/07-separacion-n-convexo/lean/Contraejemplo.lean` compila sin errores en ≈ 59 s.
- `#print axioms no_existe_Z` (l. 330) da `[propext, Classical.choice, Quot.sound]`.
- No hay `sorry`, `admit`, `axiom` ni `native_decide`.

Correspondencia con el paper:
- `SX`, `SY` (l. 36–38) y `AX` (l. 266–267) son E(X−t)₊³, E(Y−t)₊³ y E(X−t)₊², con los átomos y pesos correctos. Los átomos de masa 0 se omiten, lo que es inocuo.
- `orden_4wcx` (l. 40) cuantifica sobre todo t : ℝ. Junto con `momentos`, es exactamente X ≤_{4-wcx} Y en el sentido de la Def. 2.1.
- `no_existe_Z` (l. 279–284) cuantifica sobre toda `μ : Measure ℝ` con `IsProbabilityMeasure` e integrabilidad de z, z², z³ y |z|³, es decir, toda ley en L³. Sus hipótesis son:
  - hm1–hm3: momentos de Y, que también dan los de X para k = 1, 2;
  - h3cx: E(X−t)₊² ≤ E_μ(z−t)₊² para todo t;
  - h4cx: E_μ(z−t)₊³ ≤ E(Y−t)₊³ para todo t.

  Son exactamente las consecuencias de X ≤_{3-cx} Z ≤_{4-cx} Y para la ley μ de Z.
- Las integrales no son "falsas" (Bochner vale 0 en lo no integrable): `int_pp2` e `int_pp3` prueban la integrabilidad.
- **Las hipótesis no son vacías ni contradictorias por sí solas.** μ = ley de Y cumple todas salvo h3cx, y quitar cualquiera de los dos bloques vuelve factible el LP (§3). La contradicción sale de la interacción entre los bloques, como debe.

## 5. Denuit–Liu–Meyer (2014), IME 59:279–284

- **No accesible.** ScienceDirect exige suscripción, el registro de DIAL/UCLouvain está restringido y los discussion papers LIDAM 2014040/2014043 en IDEAS/RePEc no tienen PDF público. Sólo leí el resumen y las palabras clave (colas integradas, stationary-excess operator, representación de Khinchine).
- Según Su et al. (intro y §4):
  - DLM probaron el caso n = 3 (Prop. 3.3) para variables no negativas;
  - su intento para n ≥ 4 (Prop. 4.1) tiene huecos.
- El par es no negativo, con soporte en {0,…,5}. **Si** el enunciado de DLM para s = 4 usa las mismas definiciones (momentos 1..s−2 iguales y colas E(·−t)₊^{s−1}, o el equivalente por funciones s-convexas en un intervalo [0,b] que contenga [0,5]), el par también lo contradice. **No pude verificarlo sin el texto.** README l. 106 y TEOREMA l. 75 lo marcan correctamente como "a verificar".

## 6. Observaciones menores (no afectan la validez)

1. **Prueba del Lema 1 (TEOREMA l. 19), dirección "⇐".** Se apoya en la caracterización por utilidades, que el paper enuncia sin prueba. Hay una prueba directa más limpia:
   - E(X−t)₊^{n−1}/(n−1)! = ∫_t^∞ F̄_X^{[n−1]};
   - X ≤_{(n−1)-cx} Z da F̄_X^{[n−1]} ≤ F̄_Z^{[n−1]} punto a punto, y se integra.

   Esta dirección no se usa en el contraejemplo.
2. **El Lean no define los órdenes ni enuncia "¬ Conj. 5.1" como un único teorema.** El paso de una variable aleatoria Z a su ley μ (E f(Z) = ∫ f dμ) queda informal. Es estándar y no tiene huecos, pero convendría decirlo explícitamente en el README (l. 100).
3. **`i3` es redundante dada `i3a`** (Lean l. 281). Es inocuo.
4. **Tiempo de compilación:** README l. 102 dice ≈ 55 s; acá dio ≈ 59 s.
5. **TEOREMA l. 35:** el mínimo "0,030" en [1,2] es ≈ 0,03038. Está bien redondeado.

## Veredictos por afirmación

- Definiciones y conjetura (TEOREMA l. 7–11): **correctas**.
- Lema 1 (l. 17–19): **correcto**, aunque la prueba depende de una caracterización enunciada sin prueba (obs. 1).
- Teorema 1, parte X ≤_{4-wcx} Y (l. 27–37): **correcto** (exacto y Lean).
- Lema 2 (l. 41–44): **correcto**.
- Certificado Ψ ≤ 0 (l. 46–50): **correcto** (exacto y Lean).
- Cota E Ψ(Z) ≥ 1467/2000000 (l. 51–59): **correcta**.
- "Lectura del certificado" (l. 61): **correcta**.
- Conj. 5.2 (l. 74): para (n,m) = (4,2) y (n,k,m) = (4,3,2) también queda **refutada** (lo verifiqué).
- Denuit–Liu–Meyer (l. 75; README l. 106): **sin verificar**. El texto no es accesible.
- Lean (README l. 96–102): **compila**, sólo con los axiomas estándar, y los enunciados son fieles.
