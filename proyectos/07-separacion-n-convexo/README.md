# 07 — Separación para el orden n-convexo débil: contraejemplo con n = 4

**Estado:** El contraejemplo con n = 4 está demostrado, certificado en Lean sin `sorry` y con revisión independiente (`revision.md`, e54c697). El 02/12/2026 se agregaron resultados (revisados en una 2ª ronda, `revision_2.md`, 5b06e44, salvo TEOREMA §6):
- contraejemplos con n = 6 y n = 8 (Lean);
- la refutación de la "corrección" supp X ⊂ [min Y, max Y] (Lean);
- casos de la Conj. 5.2;
- evidencia numérica de que con n impar la conjetura vale.

Falta la revisión de Amadeo.
**Inicio:** 2026-12-02 (radar R13)

## Enunciado
Su, Guan, Zou & Hu (arXiv:2610.37025, 27/10/2026, Conjetura 5.1): para n > 2 y X, Y ∈ L^{n−1},
X ≤_{n-wcx} Y si y sólo si existe Z ∈ L^{n−1} con X ≤_{(n−1)-cx} Z ≤_{n-cx} Y.
- ≤_{n-wcx}: momentos de orden 1..n−2 iguales y E(X−t)₊^{n−1} ≤ E(Y−t)₊^{n−1} para todo t.
- ≤_{n-cx}: lo mismo y además el momento de orden n−1 igual.

Con n = 2 es la separación clásica, y con n = 3 la prueban ellos. Para n ≥ 4 dicen que la prueba de Denuit–Liu–Meyer (IME 59, 2014) "contains notable gaps".

## Resultado (ver `TEOREMA.md`)
- **Teorema 1 [demostrado, Lean]:** la Conjetura 5.1 es **falsa para n = 4**. Sean X = (3/50, 0, 11/20, 1/100, 19/50, 0) y Y = (0, 111/400, 0, 119/200, 1/20, 31/400), ambas en {0,…,5}. Entonces:
  - X ≤_{4-wcx} Y, con E X³ = 28,99 < E Y³ = 29,23;
  - no existe ninguna variable real Z ∈ L³ con X ≤_{3-cx} Z ≤_{4-cx} Y.
- La prueba es un certificado de Farkas Ψ con racionales chicos. Ψ ≤ 0 en todo ℝ y E Ψ(Z) ≥ 1467/2000000 > 0 para toda Z admisible. Usa sólo los tres momentos, el orden 3-cx en t = 5/2 y t = 3, y el orden 4-cx en t = 51/50 y t = 5.
- La dirección "⇐" de la conjetura vale siempre (Lema 1).
- **Lean:** `lean/Contraejemplo.lean`, generado por `experimentos/gen_lean.py` a partir del certificado. Contiene:
  - `momentos`;
  - `orden_4wcx` (para todo t real);
  - `psi_nopos` (para todo z real);
  - `no_existe_Z`: para toda medida de probabilidad μ en ℝ con momento absoluto de orden 3 (sólo se pide |z|³ integrable), con los momentos de Y, que domine a X en el orden 3-cx y quede debajo de Y en el orden 4-cx, se llega a `False`.

  El paso de una variable aleatoria Z a su ley μ (E f(Z) = ∫ f dμ) queda fuera de Lean: es informal, pero estándar. Compila sin `sorry` en unos 55–59 s, y `#print axioms` da propext, Classical.choice y Quot.sound.

## Resultados agregados (02/12/2026, sin revisión independiente; ver `TEOREMA.md` §4–5)
- **Conj. 5.2 [D]:** el par de n = 4 refuta:
  - 5.2(1) con (n,m) = (4,2) y (4,1);
  - 5.2(2) con (n,k,m) = (4,3,2) y (4,3,1).

  El caso (4,2,1) de 5.2(2) no se refuta: Z = X sirve.
- **n = 6 [D, L]:** también es contraejemplo (`lean/ContraejemploN6.lean`).
- **n = 8 [D, L]:** 3 certificados exactos (`exp09_cert_n8_libre_s1.json`); uno en `lean/ContraejemploN8.lean`.
- **n = 10 [D, L]:** `lean/ContraejemploN10.lean`.
- **Todo n par ≥ 4 [D] (Teorema 6, TEOREMA §7, sin revisar):** hay una familia explícita de contraejemplos. Usa el "lema del toque": D(1) = 0, y X tiene un solo átomo en (−∞, 1]. La versión discreta con racionales está verificada en forma exacta para n = 4–12 (`exp11`). El miembro con n = 4 está en Lean (`lean/FamiliaN4.lean`).
- **n impar [parcial]:** dualidad de Farkas en compactos (Lema 7, al estilo Kemperman). Falta acotar los coeficientes uniformemente en M.
- **n impar, Teorema 4 [D] (TEOREMA §6, sin revisar):** ningún certificado de Farkas sirve si n es impar. La existencia de Z sigue sin probarse.
- **supp X ⊂ [min Y, max Y] no alcanza [D, L]:** hay un contraejemplo con n = 4 (`lean/Casco.lean`). El de n = 6 también cumple esa condición.
- **n impar [N, C]:** con n = 5 y n = 7 no se encontraron contraejemplos (unos 2650 pares). Públicamente sólo se afirma eso. Con n impar, Z puede poner masa a la izquierda del soporte, y si se le prohíbe aparecen pares infactibles. Conjetura: 5.1 vale si n es impar y falla si n es par ≥ 4.
- **Denuit–Liu–Meyer 2014:** sigue inaccesible (muro de pago; el DP 2014040 de LIDAM no tiene PDF abierto; dial.uclouvain.be está restringido). Queda **a verificar**.
- **Herramientas:** `experimentos/exp09_pipeline.py` (búsqueda exacta y certificado global para n general) y `experimentos/gen_lean_general.py` (Lean automático).

## Novedad / estado del arte (chequeo del 02/12/2026)
- arXiv:2610.37025 v1 (única versión): la Conjetura 5.1 figura abierta para n ≥ 4. No encontré trabajos que la citen ni la resuelvan (búsqueda web; OpenAlex con 0 citas según el radar).
- Denuit–Liu–Meyer 2014 (IME 59:279–284) afirma la separación para todo s. El texto completo está detrás de un muro de pago y sólo leí el resumen. **Si** su definición de orden s-convexo débil coincide con la de Su et al. (X, Y no negativas), este contraejemplo también contradice su enunciado para s = 4. **A verificar con el texto.**

## Decisiones
- 2026-12-02: buscar primero contraejemplos por LP (es lo rápido y lo definitivo). En lo discreto, la existencia de Z es un LP, y un dual de Farkas en racionales certifica su infactibilidad para **toda** Z real, no sólo para las de la grilla.
- 2026-12-02: el orden 4-wcx del par se impone con coeficientes de Bernstein. Una grilla de t daba pares inválidos (`exp01`).
- 2026-12-02: certificado global en ℝ, con un término −κ(51/50 − z)₊³ sacado del Lema 2. Así Lean no necesita un lema de soporte.

## Qué sigue
- Probar (o refutar) que vale para n impar, empezando por n = 5.
- Una caracterización correcta para n par: la condición de soporte no alcanza.

## Fuentes
- Su, Guan, Zou, Hu, arXiv:2610.37025 (2026), Defs. 2.1–2.2, Thm 4.1, Conj. 5.1–5.2.
- Denuit, Liu, Meyer, IME 59 (2014) 279–284, doi:10.1016/j.insmatheco.2014.10.008.
