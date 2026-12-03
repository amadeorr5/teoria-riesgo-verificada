# Proyecto 26 — Intentos

## Intento 1 (2026-12-03): prueba completa
- Fuente verificada en el TeX de arXiv:2401.14593 (v4 = versión de Risks): Conjetura 1, contexto exponencial en θ = 1/α, Teorema 1 condicionado. Novedad: una sola cita, que no la trata.
- Reescritura como mezcla de uniformes por trozos (Lema 1); comprobada contra la fórmula del paper (`exp01`, dif. ≤ 7e-5 por cancelación en float; exacta con mpmath).
- Prueba: TP2 de las probabilidades de grupo bajo MLR (Lema 2) + media ponderada con pesos TP2 (Lema 3). [D]
- Corolarios: Teorema 1 del paper sin la conjetura; límite θ → ∞ es (t+T)/2; errata menor en el caso t = c_l (u_l/A₁ = 0/0).
- Necesidad: ventana en un grupo ⇒ g constante; lognormal en σ (no MLR) da g no monótona (`exp02`, [N]).
- Lean: `lean/ConjeturaPoudyal.lean`, 0 sorry. La TP2 de la exponencial se hizo con Cauchy (valor medio) para evitar integrales dobles; un primer intento usó `simp only at h` innecesario (sin progreso), corregido.

## Intento 2 (2026-12-03): Lema 1 en Lean
- `lean/ConjeturaCompleta.lean`: la fórmula (gTt1) del paper escrita tal cual (con la suma Σ_{i=l+1}^{r} como `Ico (j+2) (j+d+2)` y la resta natural i − 1), y d+2 trozos con fracción `alfa`, extremos `lo`/`hi` y punto medio `medio`.
- `den_eq`: telescópica + `field_simp; ring`. `num_eq`: `sum_Ico_eq_sum_range` y reindexado con `omega`.
- `conjetura_1`: TP2 de los pesos (con fracción α₀ = A₁ que puede ser 0 cuando t = c_l: se usa ≤ y el par estricto se elige (0, d+1) si t < c_l o (1, d+1) si d ≥ 1).
- Tropiezos: `simp` reescribe `k+1 = d+1` como `k = d` (dar `k ≠ d`); el orden de reescritura de índices `j+2+k−1` importaba (usar `rw` antes de `simp`).
- `PRUEBA.md` y `ConjeturaPoudyal.lean` no se tocaron (están en revisión).

## Intento 3 (2026-12-03): revisión aplicada
- `revision.md` (6320852): prueba correcta; Lema 1 verificado simbólicamente en 60 configuraciones. Corrección: con t = c_l y r = l la ventana corta un solo grupo en longitud positiva, g ≡ (c_l+T)/2 y la conjetura literal falla; no es el caso que excluye el autor (r = l − 1). "No contenida en un solo grupo" no alcanzaba (grupos semiabiertos).
- Reformulados el Corolario 2, el README y el estado: "corta al menos dos grupos en longitud positiva (t < c_l o r > l)". Agregados c_{r+1} ≤ c_m, el caso t = 0, el intervalo de unicidad vacío en el borde y la extensión a T > c_m (argumento de razón de verosimilitud de la revisión).

## Paquete (2026-12-03)
- `nota/main.tex` (DRAFT en inglés, amsart, 3 págs., AI use declaration, refs.bib exportado de DOI) y `apunte/apunte_poudyal_media_truncada.tex` (castellano, cajas de intuición/conexión, 3 ejercicios con solución). Titular: la Conjetura 1 vale si la ventana corta ≥ 2 grupos en longitud positiva (y falla trivialmente si no), para toda familia MLR.
