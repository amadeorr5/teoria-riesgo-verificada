# 14 — MLR de las probabilidades estacionarias en bonus-malus (Ágoston–Papp)

**Estado:** Pregunta abierta respondida en parte: (a) con un siniestro efectivo vale [D][L]; (a)+(b) es falsa (contraejemplo con K = 4) [D][L]; (b) uniforme queda como conjetura [N]. Revisada (96892d6), sin errores; agregados de la revisión incorporados. El Ej. 7 del paper ya tiene una falla, pero con una ley de siniestros no MLR; la nuestra es con Poisson.
**Inicio:** 2026-12-02

## Enunciado
Ágoston–Papp, ASTIN Bulletin (2025), doi:10.1017/asb.2025.10059. La MLR de π_λ en λ está probada para reglas uniformes con a lo sumo un siniestro. Quedan abiertas las reglas no uniformes y los varios siniestros por período.

## Resultados (detalle en `TEOREMA.md`)
- **Teorema A [D][L]:** con un siniestro efectivo y regla T(j) monótona arbitraria, la MLR vale para cualquier ley de siniestros con P(N=0) decreciente.
- **Contraejemplo [D][L]:** K = 4. Un siniestro sube una clase y dos o más van a la clase 4. La MLR falla entre las clases 3 y 4 para todo λ < λ' chicos; certificado en Lean con λ = 1/20 y λ' = 1/10.
- **Conjetura [C][N]:** con salto uniforme +h por siniestro y N Poisson, la MLR vale.

## Lean
- `lean/UnSiniestro.lean`: `BonusMalusA.mlr`.
- `lean/Contraejemplo.lean`: `BonusMalus.estacionaria`, `BonusMalus.mlr_falla`.
- Ambos sin `sorry` y con axiomas estándar.

## Experimentos
- `exp01_verifica.py`: el contraejemplo del relevamiento (K = 7) y las ecuaciones de corte, a 60 dígitos.
- `exp02_buscar.py`: contraejemplos mínimos y búsqueda con reglas uniformes (+h).
- `exp03_teoremaA.py`: control del Teorema A a 60 dígitos.

## Decisiones
- 2026-12-03: nota en inglés (`nota/`, DRAFT) y apunte de estudio (`apunte/`). La reducción h = 1 figura como problema abierto.
- 2026-12-02: no se redacta mail a los autores; lo decide Amadeo.
