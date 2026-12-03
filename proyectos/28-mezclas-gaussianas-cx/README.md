# 28 — Orden convexo: gaussiana contra mezcla de n ≥ 3 gaussianas centradas (radar R8)

**Estado:** Q1 respondida **negativamente** [D], revisada (`revision.md`): con n = 3 y d = 2 vale el orden convexo centrado sin el acoplamiento gaussiano (1.5); también con covarianzas definidas positivas (Corolario 2′). Umbral exacto √3 en la familia: orden convexo ⇔ (1.7) [D, revisado en `revision_2.md`; `PRUEBA_2.md`]. Certificado de Farkas en Lean. Q2 ((1.6) en el ejemplo) abierta. Nota en inglés (DRAFT, `nota/`) y apunte (`apunte/`).
**Inicio:** 2026-12-03

## Enunciado
X ~ N(0,Σ), Y ~ Σ_i p_i N(0,Σ_i) en ℝ^d. Jourdain–Pagès (JMVA 209 (2025) 105448, arXiv:2410.07958, Teorema 1.1) prueban la cadena (correl) ⇒ (1.5) ⇒ (1.6) ⇒ (1.7):
- (1.5) Existe Γ ∈ S₊(nd), con bloques diagonales Σ_i, tal que Σ ≤ (p₁I,…,p_nI) Γ (p₁I,…,p_nI)*. Es decir, un acoplamiento gaussiano (Z_i) con Cov(Σ p_i Z_i) ≥ Σ.
- (1.6) N(0,Σ) ≤_cx Σ_i p_i N(x_i,Σ_i) para todos los x_i con Σ p_i x_i = 0.
- (1.7) √(ξ*Σξ) ≤ Σ_i p_i √(ξ*Σ_iξ) para todo ξ, que equivale al orden convexo de todas las proyecciones.

Los autores escriben: "we have not been able to exhibit an example where the necessary condition is satisfied but the sufficient condition is not". Guéant (arXiv:2610.07404, Thm. 4) prueba que (1.7) ⇔ orden convexo centrado para n = 2, y deja abierto n ≥ 3.

## Qué refuta Zenodo (doi:10.5281/zenodo.23284190, versión 1.1.0-candidate, 10/10/2026, anónimo, hecho con agentes de IA, sin revisión)
- **Teorema.** En d = 2 y n = 3, con pesos (3/4, 1/8, 1/8), Σ = diag(1/3, 1/9) y Σ_i de rango uno (vectores (4/9,0), (4/3,4/3), (4/3,−4/3)), vale (1.7), pero el testigo φ = max(|x|+|y|−1/24, 2|y|) da E φ(X) − E φ(Y) > 37/18432.
- Por lo tanto (1.7) no implica el orden convexo centrado, ni (1.6), ni (1.5). Con ruido común δI se obtiene la versión con covarianzas definidas positivas.
- El registro mismo aclara: "Our example does not decide whether full convex order can hold without that sufficient Gaussian-block certificate".

**Verificación nuestra [D, a mano].** Revisamos cada paso:
- la condición direccional, √(3a²+b²) ≤ |a| + max(|a|,|b|);
- la identidad de φ₀;
- P(|X₁| > |X₂|) = 2/3;
- la cota de la densidad de la seminormal;
- la aritmética 1/288 − 27/18432 = 37/18432.

Todo es correcto. Además (1.5) falla de forma directa:
- Con Z_i = v_i g_i y R la correlación de (g_i), vale tr(W R Wᵀ) ≤ 4/9 = tr Σ, con igualdad sólo si R = 11ᵀ.
- En ese caso W R Wᵀ = diag(4/9, 0), que no domina a Σ.

Numérica en `experimentos/exp01`: brecha por cuadratura 0,00333 > 37/18432 ≈ 0,00201 [N].

## Lo que queda abierto
- **(Q1)** ¿El orden convexo centrado, N(0,Σ) ≤_cx Σ p_i N(0,Σ_i), implica (1.5)? Es decir, ¿el certificado de acoplamiento gaussiano es también necesario?
- **(Q2)** ¿(1.6) ⇔ (1.5)? ¿Orden centrado ⇔ (1.6)?
- **(Q3)** Para la familia de la Prop. 3 de Zenodo con p ≤ 2/3, ¿vale el orden convexo? El registro no afirma nada.
- **Q1 resuelta (03/12):** ver `PRUEBA.md`. Idea original: Un acoplamiento no gaussiano de los Z_i ~ N(0,Σ_i) con N(0,Σ) ≤_cx Σ p_i Z_i también es suficiente (por martingala, tomando un índice independiente). Si en d = 2 y n = 3 hay casos donde un acoplamiento no gaussiano funciona y el SDP (1.5) es infactible, eso responde Q1 negativamente. Hace falta un SDP: cvxpy no está instalado en el `.venv`.

## Decisiones
- 2026-12-03: no se reformaliza el contraejemplo de Zenodo en Lean (esperanzas gaussianas en 2D; costo alto y poco valor). Se informa al coordinador antes de atacar Q1.

## Fuentes
- B. Jourdain, G. Pagès, "Convex comparison of Gaussian mixtures", J. Multivariate Anal. 209 (2025) 105448, doi:10.1016/j.jmva.2025.105448; arXiv:2410.07958 (TeX leído).
- O. Guéant, arXiv:2610.07404 (2026).
- Anónimo, "Projection tests fail for three centred Gaussian components", Zenodo, doi:10.5281/zenodo.23284190 (versión 1.1.0-candidate).
