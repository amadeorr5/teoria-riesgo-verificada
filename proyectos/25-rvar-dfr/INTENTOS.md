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

## Intento 3 (2026-12-03): unicidad de la raíz, inf, β = 1
- **Revisión 2 (63fb513): Teorema 2 correcto.** Se aplicaron R1 ("=" en el régimen 1), R2, R3 y R4.
- **Unicidad de la raíz [D].** Cada punto de la rama mixta pasa un certificado KKT. En sympy, el contacto en 0 coincide con la condición de Lagrange (también para r general), y Den − N = E(2−s)(E−1−c) > 0. La igualdad en Cauchy–Schwarz da unicidad del maximizador, de donde M es inyectiva y por lo tanto monótona.
- **Inf (Teorema 3).**
  - La conjetura "inf = 0" es falsa: W = 0 ⟺ m₂ ≥ 2/(1−β), por la falta de memoria y m₂ ≥ 2μ² en la parte condicional.
  - El certificado es el espejo del sup: quiebre en [y_β − 1, y_β).
  - exp05 (SLSQP) y exp06 (1-D más certificado) [N].
  - exp07: condiciones de rama en 2000 pares (α,β); fallan sólo α = 0 (estructura distinta, abierto) y la grilla en α = 0,02.
- **β = 1.** El Teorema 2 vale con κ = 1 + y_α (cambios en los pasos 1, 4, 5 y 6). El inf con "=" es TVaR(Exp(1)) y no se alcanza. exp06 (iv) [N].
- **Espejo con la §4 IFR de la fuente.** 𝒢₂ (dos escalones) ↔ régimen mixto, y 𝒢₁ (demora) ↔ átomo + exponencial. Para TVaR, IFR usa sólo 𝒢₁; DFR usa el mixto si α > 1 − 1/e y m₂ es chico.

## Intento 4 (2026-12-03): regímenes del inf probados
- Con t = y_β − c, ρΓ/e^c = F(t) = ρκ − 1 + (1−t)e^{−t} + (1−β)t(2+y_β−t) (sympy).
- Signos:
  - F(0) = ρκ > 0;
  - F(1) = e^{−y_α}(1+y_α−e^{y_α}) < 0;
  - F en c = y_α vale ρ(κ−y_α−2)(e^{y_α}−1−y_α) < 0.
- Con el primer cero t₁ y c₁⁻ = y_β − t₁, Γ > 0 a la derecha de c₁⁻ y N₋(c₁⁻) > 0 (identidad Den − N = ED − D'(2E−2−c)). Con eso, la unicidad de (b) da la cobertura de los regímenes.
- α = 0: F = (1−t)(1−β)(e^c−1−c), así que c₁⁻ = (y_β−1)_+. Los "sin rama" de exp07 eran exactamente los casos y_β ≤ 1, sin régimen mixto.
- exp08: fórmulas contra 1-D a ≤ 1,1e-7 en 9 pares (4 con α = 0). En PRUEBA §3.6, sin tocar la §3.3, que está en revisión.

## Intento 5 (2026-12-03): revisión 3 aplicada; DFRA
- **Revisión 3 (7918034): todo correcto, incluida la §3.6.** Se aplicaron sus precisiones:
  - α = 0 en la l. 255 (sí hay rama mixta si β > 1−1/e);
  - D₋′ = −r′;
  - en la §3.4, "tal cual" restringido fuera del régimen 1, donde el sup se alcanza con "=" y el maximizador no es único;
  - "no se alcanza" sólo con α > 0;
  - el Thm 4.4 de la fuente es sólo para el sup;
  - W = W_≤.
- **Nota.** Abstract corregido (κ > 1, el max(2, ·), "reduced"); recuadro con el estado real de las revisiones; "or g = y" en el Teorema 2(a); Teorema 3(c) probado con la §3.6; corolario TVaR restringido; "sup of TVaR"; la convención de Barlow–Proschan suavizada (no verificada contra BM64). **Apunte** actualizado igual.
- **DFRA, sólo media (Teorema 4, §3.7).**
  - Lema A: DFRA ⟺ g(y)/y no decreciente, con prueba en los dos sentidos.
  - Los rayos son y1{y>c}, con átomo y hueco, y E = (1+c)e^{−c}.
  - sup = κ/((1−α)(1+y_α)), con extremo único αδ₀ + cola (y_α + Exp(1)) reescalada; inf = 0.
  - exp09: LP propio y leyes concretas.
  - Sengupta (1994, doi:10.1017/s0021900200045332) da cotas de confiabilidad DFRA en función de la media, así que el límite VaR probablemente es clásico. No lo verifiqué contra el artículo.
- **DFRA con segundo momento.**
  - exp10 (SLSQP) y exp11 (1-D): soporte {0, y_α} para el sup y {0, y_β} para el inf.
  - Argumento: ψ′ = ce^{−c}·[término monótono] en cada tramo, así que los extremos de ψ caen en {0, y_α, y_β}. Alcanza con chequear η ≥ 0 y el signo en el tercer punto (exp12).

## Intento 6 (2026-12-03): DFRA con segundo momento, Teorema 5
- ψ′ = ce^{−c}B(c), con B monótona en [0, y_α) y en [y_α, ∞) para el sup (en y_β salta hacia arriba), y en [0, y_β] y [y_β, ∞) para el inf. Así ψ es cuasi-convexa (o cuasi-cóncava) por tramos, y los contactos en los dos puntos del soporte bastan.
- Los multiplicadores salen en forma explícita, con η > 0 (sympy).
- Resultado: sup = κ + u(s_α − κ) e inf = (1−u)κ, con u raíz de una cuadrática.
- exp12: 3376 casos con la cota activa, sin fallas.
- Comparación: en DFR el régimen mixto es una ecuación escalar; en DFRA todo es cerrado, porque los rayos tienen salto.

## Intento 7 (2026-12-03): NWUE, IMRL y DMRL con sólo la media; NWU por LP
- Cambio de variable: τ(y) := TVaR_{1−e^{−y}}(X), con τ(0) = 1 y τ′₋ = τ − g =: M. RVaR es lineal en τ y sólo lo evalúa en dos puntos: (β−α)RVaR = e^{−a}τ(a) − e^{−b}τ(b).
- Lema B: m(t) = τ(Λ(t)) − t.
  - NWUE ⟺ M ≥ 1.
  - DMRL (sin átomo en 0) ⟺ τ cóncava.
  - IMRL ⟹ no hay huecos, g(0+) = 0 y M no decreciente.
- Resultados (Teorema 6, PRUEBA §3.9):
  - NWUE: sup = 1/(1−α) − δ, con extremo αδ₀ + (α/(1−α) + Exp(1)).
  - IMRL: sup = sup DFR (max_W W(κ − ln W)).
  - DMRL: rayos τ_c = 1 + min(y,c) (exponencial truncada en c, con la masa e^{−c} restante en c + 1); sup = 1 + y_α, inf = min(1, κ).
  - inf = 0 para β < 1 en NWUE e IMRL.
- exp13: LP NWUE independiente en el dominio t, con una cola exponencial (sin ella el LP es infactible: ninguna ley de soporte acotado es NWUE). Coincide con la estructura predicha, y la brecha de grilla es ≤ 1,8·10⁻².
- exp13 (2): el chequeo con leyes discretas equiprobables estaba mal diseñado, porque esas leyes tienen huecos. Lo rehice con leyes continuas (exp13b): IMRL sin violaciones.
- NWU: LP sobre g superaditiva. El óptimo es el rayo DFRA en 3 de 4 pares; en (0,9; 0,99) la diferencia es de 5·10⁻³, del orden de la grilla. Conjetura: sup_NWU = sup_DFRA.
- Pausado: el coordinador asignó R30.

## Intento 8 (2026-12-03): revisión 5 aplicada
- La revisión 5 (f40dc81) encontró correcto el Teorema 6. Apliqué O1–O5:
  - recíproca de NWU (Λ subaditiva ⇒ g superaditiva), así que NWU ⟺ g superaditiva;
  - encabezado "NWU [N, C]", con la advertencia de que en (0,9; 0,99) el LP queda por encima de DFRA;
  - convención de IMRL (átomo en 0; sin él, el sup con κ > 1 y el inf 0 no se alcanzan);
  - ν({0}) = 1 − τ′(0+), con el rayo τ₀ = δ₁;
  - en el abstract de la nota, los umbrales q y "cone of functions"; DOI único para Sengupta (10.2307/3215155).
- El Teorema 6 está agregado a la nota (7 páginas) y al apunte (6 páginas).
- La declaración de IA de la nota sigue ahora la convención de borrador: "will be reviewed by the author".

## Intento 9 (2026-12-03): NWU, el par (0,9; 0,99)
- exp14: dos LP con cotas en los dos sentidos. (U) es una relajación válida con L_i = g(ih). (F) usa funciones escalonadas, que son superaditivas si y sólo si lo es G en la grilla; se extienden con la envolvente mínima, con la cola acotada. (0,9; 0,99): con N = 60, [9,2577; 9,635].
- El óptimo de (F) tiene forma rampa–meseta. exp14b da la familia cerrada g(y) = max_j j·min(c + y/j − a, c + t), superaditiva por partición. Optimizada da 9,264640 > sup_DFRA = 9,225326. exp14c la controla con quad, superaditividad al azar y Monte Carlo.
- Hallazgo más simple: la geométrica (g = ⌊y/a⌋) da α/(1−α) si b ≤ 2a, por encima de DFRA si y sólo si δ > (1−α)(1+y_α). Ejemplos: (0,8; 0,9), (0,9; 0,95), (0,95; 0,99), (0,99; 0,999).
- **Conclusión: la conjetura sup_NWU = sup_DFRA es falsa [D].** El sup exacto queda abierto: conjeturas C1 (geométrica óptima si b ≤ 2a y δ ≥ (1−α)(1+y_α)) y C2 (máximo de la familia rampa–meseta).
- Por qué exp13 no lo vio: g lineal a trozos con cola lineal no representa escalones.

## Intento 10 (2026-12-03): C1 y el régimen de la geométrica
- exp15: LP dual con pares en la grilla. Es riguroso pero converge lento (error relativo ~V·h), porque los pares solos tienen que encadenarse.
- exp16: LP dual con k-tuplas iguales (g(ks) ≥ k g(s)), exacto en t. En (0,9; 0,95), con U = 300, da 9,0044 → 9. Las masas por k tienden a (1−q)²q^{k−1}.
- Medida analítica: s_k = a + Z/k, con Z ~ Exp(1) | Z < a. C(t) = 0 exacto en t ≥ 2a y C(a+x) = H(x). Además H ≥ H_F, que es convexa en u = e^{−x} y se anula en u = 1, así que H_F ≥ 0 ⟺ H_F′(1) ≤ 0 ⟺ β ≤ β* = α + α²(1−α)/(2−α).
- El recíproco sale de perturbar la escalera (familia con c = 1 y t chico): el primer orden es neutro y el segundo es ∝ (q−r)(1+q)/(1−q)² − q.
- exp17/17b/18 lo confirman: los umbrales numéricos coinciden con β* con 5 cifras en α = 0,8, 0,9 y 0,95.
- **C1 como estaba enunciada es falsa** (contraejemplos (0,9; 0,98) y (0,75; 0,9)). Se reemplaza por el Teorema 8, que no tiene revisión.
- NWUE/DMRL con segundo momento: no empezado en esta sesión.

## Intento 11 (2026-12-03): NWUE y DMRL con segundo momento (Teorema 9, §3.12)
- Observación clave: E X² = 1 + ∫M²e^{−y} con M = τ′. Con eso RVaR es lineal en M y el segundo momento es cuadrático, sobre clases convexas (NWUE: φ = Me^{−y} no creciente y ≥ e^{−y}; DMRL: M no creciente en [0,1]).
- NWUE sup e inf, y DMRL sup (m₂ ≤ 1+α) e inf (κ ≤ 1): problemas convexos, certificados de Lagrange con bloques constantes. Formas cerradas.
- DMRL sup (m₂ ≥ 1+α) e inf (κ ≥ 1): la restricción activa es "Q ≥ s" (no convexa). Se reduce por puntos extremos (Bauer; medidas con dos átomos) a una minimización escalar. Para el inf, la desigualdad W(t) ≥ min(t, κ−1) y la convexidad de φ^{−1} descartan los otros puntos extremos.
- Tropiezo: al principio numeré los scripts exp15–exp18, que ya existían (exp15_dual_nwu, exp16_dual_tuplas, exp18_teorema_nwu). Sobrescribí `exp18_salida.txt` y lo restauré con git; los scripts nuevos quedaron como exp19–exp21.

