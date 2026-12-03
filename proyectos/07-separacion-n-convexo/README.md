# 07 — Separación para el orden n-convexo débil: contraejemplo con n = 4

**Estado:** Contraejemplo demostrado en papel y certificado en Lean, sin `sorry` (02/12/2026). Falta la revisión de Amadeo y una revisión independiente.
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
  - `no_existe_Z`: para toda medida de probabilidad μ en ℝ con momento absoluto de orden 3, con los momentos de Y, que domine a X en el orden 3-cx y quede debajo de Y en el orden 4-cx, se llega a `False`.

  Compila sin `sorry` en unos 55 s, y `#print axioms` da propext, Classical.choice y Quot.sound.

## Novedad / estado del arte (chequeo del 02/12/2026)
- arXiv:2610.37025 v1 (única versión): la Conjetura 5.1 figura abierta para n ≥ 4. No encontré trabajos que la citen ni la resuelvan (búsqueda web; OpenAlex con 0 citas según el radar).
- Denuit–Liu–Meyer 2014 (IME 59:279–284) afirma la separación para todo s. El texto completo está detrás de un muro de pago y sólo leí el resumen. **Si** su definición de orden s-convexo débil coincide con la de Su et al. (X, Y no negativas), este contraejemplo también contradice su enunciado para s = 4. **A verificar con el texto.**

## Decisiones
- 2026-12-02: buscar primero contraejemplos por LP (es lo rápido y lo definitivo). En lo discreto, la existencia de Z es un LP, y un dual de Farkas en racionales certifica su infactibilidad para **toda** Z real, no sólo para las de la grilla.
- 2026-12-02: el orden 4-wcx del par se impone con coeficientes de Bernstein. Una grilla de t daba pares inválidos (`exp01`).
- 2026-12-02: certificado global en ℝ, con un término −κ(51/50 − z)₊³ sacado del Lema 2. Así Lean no necesita un lema de soporte.

## Qué sigue
- n ≥ 5 (la misma técnica); la Conjetura 5.2; el enunciado de Denuit–Liu–Meyer.
- Buscar una caracterización correcta, por ejemplo con supp X ⊂ [min Y, max Y].

## Fuentes
- Su, Guan, Zou, Hu, arXiv:2610.37025 (2026), Defs. 2.1–2.2, Thm 4.1, Conj. 5.1–5.2.
- Denuit, Liu, Meyer, IME 59 (2014) 279–284, doi:10.1016/j.insmatheco.2014.10.008.
