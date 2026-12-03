# Intentos — Proyecto 20 (R19: inf-convolución de ΛVaR con Λ no monótona)

## Intento 1 (2026-12-03): elección del problema y contraejemplo
- **Por qué R19 y no las otras opciones.** El coordinador ofreció tres caminos.
  - **(b) Proyecto 07 con n impar ≥ 5.** El Teorema 4 descarta certificados de Farkas del tipo usado. Los "toques" del Lema 5′ resultaron artefactos de grilla (intento 8 del 07). Una prueba positiva exige controlar el cono de funciones d-monótonas con cotas uniformes en M. Las chances de cerrarlo en una sesión son bajas.
  - **(a) Proyecto 08.** No es maquinaria mía (lo llevó otro prover) y sus bordes (σ = −2, |θᵢ| = 1) son casos residuales.
  - **(c) Un ítem nuevo del PLAN.** R4, R6, R11 y R18 los está mirando otro prover. R12 está descartado, R8 probablemente ya refutado (Zenodo), R20 tiene competencia anunciada y R17 está lejos del núcleo actuarial.
  - R19 es una pregunta de sí o no, explícita en la conclusión del paper. Tiene estructura finita (conjuntos y niveles) y un mecanismo candidato claro: los conjuntos de nivel de una sola Λ están anidados, pero las sumas de Minkowski de conjuntos de nivel de Λ no monótonas no tienen por qué estarlo.
- **Qué se hizo.**
  - Leí la fuente TeX de arXiv:2511.00717v1: definiciones, Teorema 5.1 (downsets), Prop. 5.2 y §7. También Liu–Tsanakas–Wei (versión publicada en City Research Online), donde §3.1 deja abierto el caso de creencias heterogéneas generales.
  - Armé el ejemplo de `TEOREMA.md`: dos agentes con Λ escalonadas (jorobas en [0,1], [10,11] y [100,101]) y probabilidades constantes por celdas.
- **Resultado.**
  - **Teorema 1 [D]:** la inf-convolución no es ΛVaR^w para ninguna (Λ, w). La prueba es directa desde las definiciones (Lemas 1–3) y no usa la fórmula del paper.
  - `exp01` [N] verifica en fracciones exactas:
    - los costos c_E(u) y la tabla de niveles que cubren A, B y Ω;
    - las asignaciones de las cotas superiores;
    - una búsqueda al azar de asignaciones, que no baja de las cotas inferiores probadas.
  - Variante finita con agentes idénticos (capacidad no subaditiva) en TEOREMA §4.
- **Decisión.** Pedir revisión independiente y, después, formalizar la variante finita en Lean.
