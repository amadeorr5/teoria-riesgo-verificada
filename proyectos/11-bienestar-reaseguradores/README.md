# 11 — Bienestar de los reaseguradores y grado de competencia (Liang–Xia–Zou)

**Estado:** Afirmación demostrada (en papel y en Lean, sin `sorry`); también se encontró un error en la fórmula (4.1) del paper. Falta revisión independiente.
**Inicio:** 2026-12-02

## Enunciado
Z. Liang, Y. Xia, B. Zou, *A two-layer stochastic game approach to reinsurance contracting and competition*, Insurance Math. Econom. 119 (2024), doi:10.1016/j.insmatheco.2024.09.002, arXiv:2405.06235.

> Sec. 3: "we conjecture that … the reinsurers' welfare decreases when competition intensifies. We … numerically confirm the latter in the next section."

En fórmulas: f_i* es creciente en λ₁ y en λ₂ para i = 1, 2.

## Resultados (detalle en `TEOREMA.md`)
- **Error en (4.1) [D].** El corchete correcto es [−θᵢθⱼ + ½δᵢ(θⱼ − λⱼθᵢ)] con prefactor σ²δᵢδ₀²; el del paper sólo vale si δ₀ = 1. Con la fórmula impresa la monotonía falla en ≈ 30 % de casos al azar [N].
- **Forma cerrada [D][L].** f_i* = −σ²δ₀²δᵢ(θⱼ*)²(T−t) / (2(δ₀(1+λⱼ) + 2θⱼ*)(δ₀δᵢ(1+λⱼ) + 2(δ₀+δᵢ)θⱼ*)). Además, la mejor respuesta del paper es el único minimizador global.
- **Teorema [D][L].** Al subir λ₁ o λ₂ bajan las dos primas de equilibrio y **los dos reaseguradores empeoran estrictamente**.

## Estado de la formalización
- `lean/Bienestar.lean`: compila sin `sorry`; los axiomas son estándar.
- Teoremas: `tasa_phi`, `minimizador_unico`, `equilibrio_decrece` y `bienestar_decrece`.
- Queda fuera de Lean el modelo estocástico (HJB y verificación del paper).

## Experimentos
- `exp01_formulas.py`: verifica (3.5) y encuentra el error en (4.1).
- `exp02_barrido.py`: 20.000 casos, signos de las derivadas con la fórmula correcta y con la impresa.
- `exp03_envolvente.py`: forma cerrada de m y sus derivadas.
- `exp04_phi.py`: propiedades de φ.
- `exp05_minimo.py`: tasa − m como cuadrado.
- `gen_polinomios.py`: numeradores positivos que usa el archivo Lean.

## Decisiones
- 2026-12-02: el enunciado de Lean compara dos equilibrios cualesquiera (sin usar derivadas ni existencia); así evita el teorema de la función implícita.
- 2026-12-02: no se redacta mail a los autores; lo decide Amadeo.

## Fuentes
- Liang–Xia–Zou, fuente LaTeX de arXiv:2405.06235 (versión aceptada), leída el 02/12/2026.
- Recotejado el 03/12/2026 en la fuente LaTeX de arXiv:2405.06235v2 (`LXZ_accepted.tex`): la expresión impresa de f_i* (ecs. (4.1)–(4.2)) y las Figs. de f_i* están en la **§4.2** ("Sensitivity Analysis for the Reinsurers"; la §4 tiene sólo 4.1 y 4.2, así que el "§4.3" de `revision.md` es un desliz). En la prueba del Teo. 3.3, φ_i' se escribe como cociente con numerador de coeficientes positivos: respalda la atribución del Lema (i) de la nota.
