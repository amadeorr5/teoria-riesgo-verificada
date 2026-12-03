# 13 — Dados cargados: distancia L¹ de p∗q a la uniforme (Metya–Mukherjee, Conj. 4.7)

**Estado:** Conjetura abierta. Cota inferior (4√3−6)/(2n−1) ≈ 0,928/(2n−1) demostrada [D][L]; evidencia numérica para n ≤ 10, sin contraejemplos. Falta revisión independiente.
**Inicio:** 2026-12-02

## Enunciado
min_{p,q} ‖p∗q − u‖₁ = 1/(2n−1) para n ≥ 3 (arXiv:2609.38243, Conj. 4.7). El paper da sólo la cota superior.

## Resultados (detalle en `TEOREMA.md`)
- `lean/CotaInferior.lean`: `DadosCargados.cota_inferior`, sin `sorry`.
- `exp01_busqueda.py`: LP alternados, n = 3..10.
- `exp02_relajacion.py`: la relajación por bloques no supera 0,928.

## Decisiones
- 2026-12-02: se publica la cota parcial como resultado del proyecto; no se redacta mail a los autores.
