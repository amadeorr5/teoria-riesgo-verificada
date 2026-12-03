# 25 — Intentos

## Intento 1 (2026-12-03)
- Fuente leída (TeX de arXiv:2506.23073 v1). La pregunta abierta está en la §6, primer ítem.
- Representación X = g(Y), con Y ~ Exp(1) y g = Λ^{-1} convexa (DFR). El RVaR es lineal en g y el cono de las g está generado por (y−c)_+.
- **Teorema 1 [D] (sólo media).** sup_DFR RVaR_{α,β} = κ si κ ≤ 1 y e^{κ−1} si κ ≥ 1, con κ = RVaR_{α,β}(Exp(1)). El inf es 0 si β < 1, y TVaR_α(Exp(1)) si β = 1. Coincide con Barlow–Marshall para VaR y con 1/(1−α) para TVaR.
- exp01 [N]: grilla contra fórmula (diferencia 0 en 2000 pares); 3000 g convexas al azar, 0 violaciones.
- Media y varianza: problema convexo. En exp02 el óptimo tiene un quiebre interior en (0, y_α) y quizá pendiente en 0. Conjetura [C] en la PRUEBA §3.
- Novedad: arXiv, OpenAlex y Crossref sin trabajos posteriores; la charla de SUSTech (27/10/2025) trata sólo IFR.

## Intento 2 (2026-12-03): media y varianza
- Precisiones de la revisión aplicadas a §0–2 y §4: alcance, convenciones DFR, encuadre de la novedad, O1, O2 y la observación sobre 𝓕*.
- **exp03 [N]:** la reducción 1-D sobre la familia g_{c,u} = (1−u)y + u e^c (y−c)_+ coincide con el SLSQP de exp02 en los 15 casos (dif ≤ 5,5e-4, siempre a favor de la 1-D).
- **Teorema 2 [D, sin revisión].** Es la PRUEBA §3. La prueba:
  - existencia por Arzelà–Ascoli más integrabilidad uniforme;
  - multiplicadores por separación en ℝ³ (Slater con (1±δ)y);
  - ψ'' = e^{−c}φ, con φ no creciente por tramos y saltos ±1/(β−α) en y_α, y_β. Excluye contactos en [y_α,∞) y da a lo sumo uno en (0,y_α);
  - la tangencia en c₁ da κ−2 ≤ c₁ ≤ κ−1.
- **Regímenes:**
  - sólo media si m₂ ≥ 2e^{κ−1};
  - (m₂/2)(κ − ln(m₂/2)) si 2e^{κ−2} ≤ m₂ ≤ 2e^{κ−1}, con certificado KKT explícito;
  - mixto si m₂ < 2e^{κ−2} (κ > 2): curva parametrizada por c, con ū(c) cerrada.
- **exp04 [N]:** fórmulas = 1-D a 1e-8 en 6 pares × 9 valores de m₂; certificado ψ ≤ 1e-5; M monótona en la rama mixta.
- Abierto: probar la monotonía de M; revisión independiente.
