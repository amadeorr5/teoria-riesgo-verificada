# Proyecto 24: revisión independiente

**Fecha:** 2026-12-03.

**Alcance:** `PRUEBA.md` completo (Teoremas 1, 1′, 2 y 3; Props. 4 y 5) y la novedad. Los números de los `exp0*` no se revisaron uno por uno: se recalculó lo esencial con código propio.

**Fuentes:**
- TeX de arXiv:2412.00655v2, bajado del e-print de arXiv.
- Tesis de Q. Ren (UWSpace, hdl:10012/23679), PDF pasado a texto con pdftotext.

**Script:** `experimentos/revision.py`.
- Es independiente del código del proyecto.
- Corre con `.venv` en unos 2 minutos.
- La salida está en `experimentos/revision_salida.txt` y termina en "TODO OK".

## Resumen

| Afirmación | Veredicto |
|---|---|
| (1) Definiciones, Prop. 1 (`prop:counter`) y texto de la Conclusión | **Correctos y bien citados** |
| (2) Teorema 1 (J y S como mínimos sobre asignaciones de átomos) | **Correcto** |
| (2′) Teorema 1′ (X general, Bauer) | **Correcto** |
| (3) Teorema 2 (n ≥ 3: □⁻ = min{J, S, pares}) | **Correcto.** La división en casos es exhaustiva |
| (4) Teorema 3 (n = 2: mínimo sobre K! permutaciones) | **Correcto** |
| (5) Props. 4 y 5 (□⁻ = 1073/50 < min(J, S) = 10739/500) | **Correctas.** Verificadas en aritmética racional exacta |
| (6) Fuerza bruta independiente | **Coincide en todos los casos** |
| (7) Novedad | **Confirmada en la tesis de Ren.** Los trabajos que citan la fuente no los releí |

## 1. Fuente

**Definiciones** (TeX l. 258–300, 331–440).
- (Ω, 𝓕, P) es un espacio **sin átomos** y 𝒳 = L^∞ en §4.
- ρ_h(X) = ∫_0^∞ h(P(X ≥ x))dx + ∫_{−∞}^0 (h(P(X ≥ x)) − h(1))dx. Es decir, h se aplica a la **supervivencia con ≥**.
- 𝓗 son las h crecientes con h(0) = 1 − h(1) = 0. No se pide continuidad.
- Dual: h̃(t) = h(1) − h(1 − t), con ρ_h(X) = −ρ_{h̃}(−X).
- La contramonotonía es de a pares, (X(ω) − X(ω′))(Y(ω) − Y(ω′)) ≤ 0 casi seguramente, y □⁻ es el ínfimo sobre 𝔸ₙ⁻(X).
- `PRUEBA.md` §0 lo reproduce fielmente: h̃(t) = 1 − h(1 − t), porque h(1) = 1.

**Prop. 1 (`prop:counter`, l. 377–383).** Viene de Lauzier–Lin–Wang. `PRUEBA.md` l. 85 la cita palabra por palabra:
- hipótesis: n ≥ 3 y al menos tres componentes no degeneradas;
- formas (X − m)1_{A_i} + m_i, con m = Σm_i ≤ essinf X o m ≥ esssup X.

**Conclusión (l. 958–970).** Dice: "finding a closed-form characterization of the counter-monotonic inf-convolution becomes challenging, and it is not our focus in this paper".
- No lo plantean formalmente como problema abierto, pero sí lo dejan sin resolver.
- La cita del README es literal.
- Cor. 1 (l. 525–528) cubre el caso en que algún h_j es el mínimo puntual. Por eso lo abierto es "sin agente mínimo", como dice el README.

## 2. Teorema 1 (`PRUEBA.md` l. 36–63): correcto

**(a) y (b).** El costo de una asignación de 𝒥 es m + Σρ((X − m)1_{A_i}).
- Para m < x₁ vale costo(m) = costo(x₁) + (x₁ − m)(Σh_i(P(A_i)) − 1).
- Ese término es ≥ 0 porque h_i(t) ≥ t. Esto vale para h cóncava en [0,1] con h(0) = 0 y h(1) = 1, aun con salto en 0.
- En 𝒥, m > x₁ no está permitido (m ≤ essinf X). Así que **m fuera de [x₁, x_K] nunca ayuda.** ✓

**(c).** La fórmula por capas es correcta. Toda d del producto de símplices se realiza, partiendo cada {X = x_k}, porque el espacio no tiene átomos.

**(d).** Para una función cóncava en un politopo vale f(Σλ_v v) ≥ Σλ_v f(v) ≥ min_v f(v).
- No hace falta continuidad.
- Los vértices son las σ. ✓

**(e).** El paso a −X es correcto.
- Con h̃_i convexas, h̃(t) ≤ t (también si h̃ salta en 1) y el máximo de una función convexa se alcanza en un vértice.
- Rehice la reindexación de niveles de −X y da exactamente la fórmula de S. ✓

**Lema 0.** Es la dirección fácil de la Prop. 1. La prueba directa es correcta.

**Observación (J, S ≤ min_j ρ_{h_j}).** Correcta: con σ ≡ j, J y S valen las dos ρ_{h_j}(X).

**Teorema 1′ (l. 186–201): correcto.**
- Compacidad: F es compacto débil-*. Como L¹(μ_X) es separable, los acotados son metrizables y alcanza con sucesiones.
- Φ es cóncava y s.c.i.:
  - la integral interior es continua;
  - h_i es continua en (0,1] y s.c.i. en 0;
  - h_i no puede saltar en 1, porque es creciente con h(1) = 1 y h ≥ t;
  - después se aplica Fatou.
- El principio de Bauer da un mínimo en un punto extremo, y los extremos son indicadoras.
- **Detalle bien resuelto.** Sólo se realizan los extremos, con A_i = {X ∈ S_i}. Un f cualquiera podría no ser realizable sin aleatorización independiente de X: por ejemplo, con Ω = [0,1] y X la identidad. Pero eso no hace falta, porque toda partición da algún f ∈ F, que es la cota inferior. ✓

## 3. Teorema 2 (l. 72–91): correcto

**Los casos son exhaustivos:** ≥ 3, exactamente 2, o ≤ 1 componentes no degeneradas. ✓
- **≥ 3:** por la Prop. 1, la asignación está en 𝒥 ∪ 𝒮, así que su costo es ≥ min(inf_𝒥, inf_𝒮).
- **Exactamente 2:** usa que □⁻_{ij}(Y + c) = □⁻_{ij}(Y) + c.
  - Vale porque sumar una constante a una componente preserva la contramonotonía.
  - El texto lo usa sin decirlo y conviene escribirlo.
- **≤ 1:** el costo es ρ_{h_i}(X), que es ≥ J (σ ≡ i).
- **Cota superior:** los pares completados con constantes y las asignaciones de 𝒥 ∪ 𝒮 son contramonótonos (Lema 0). ✓

## 4. Teorema 3 (l. 93–146): correcto

**(a) Representación.** (X₁, −X₂) comonótona da f(Z), g(Z), y con Z = F_Z⁻¹(U_Z) queda X₁ = q₁(U) y −X₂ = q₂(U), con q₁ y q₂ crecientes. ✓

**(b) Costo.** Para g creciente y acotada, ρ_h(g(U)) = g(0+) + ∫h(1 − u)dg(u).
- Verificado con un escalón: el peso del salto en u₀ es h(1 − u₀).
- El signo de la parte h̃₂ es correcto. ✓

**(c) Jordan.** La descomposición de Jordan es la descomposición minimal, así que ν = dq₁ − μ⁺ = dq₂ − μ⁻ ≥ 0.
- costo = C(q) + ∫(h₁ − h̃₂)(1 − u)dν ≥ C(q), porque h₁(t) ≥ t ≥ h̃₂(t).
- La igualdad se alcanza con q₁ = q(0+) + μ⁺((0, ·]), que es contramonótona y suma X. **La Jordan es óptima.** ✓

**(d) Bloques.** La versión continua a derecha toma valores en el conjunto finito {x_k}. Los saltos son ≥ min Δ y la variación es finita, así que hay finitos bloques.
- La realizabilidad vale en un espacio sin átomos. ✓

**(e) Vértices y reducción a permutaciones.** Con el patrón fijo, C es cóncava en las longitudes, así que el mínimo está en un vértice: un bloque de longitud positiva por valor.
- Sacar los bloques de longitud 0 no sube el costo. Una forma más limpia de decirlo: φ_T(D) = D⁺h₁(T) − D⁻h̃₂(T) es positivamente homogénea y convexa (h₁(T) ≥ h̃₂(T)), por lo tanto subaditiva.
- En los extremos, T = 1 da φ(D) = D y T = 0 da φ ≡ 0. ✓
- Así se llega a permutaciones de átomos enteros. ✓

**Relación con J y S.** Las permutaciones en "V" son exactamente asignaciones jackpot de dos agentes (m = x₁; A₂ = la rama decreciente) y las en "Λ" son scapegoat.
- Con K ≤ 3 toda permutación es monótona, V o Λ, así que □⁻ = min(J, S). ✓
- Script §4: 300 casos al azar, ninguna V por debajo de J ni Λ por debajo de S, y la igualdad para K ≤ 3.

## 5. Props. 4 y 5: correctas, en aritmética exacta (script §1)

**Las h.**
- h₁ y h₂ son cóncavas, con pendientes 6/5 > 9/10 y 3/2 > 51/50 > 4/5.
- Se cruzan: h₂ > h₁ cerca de 0 y h₂(1/3) = 91/250 < 2/5. Así que ningún agente es el mínimo.

**Valores.**
- J = 537/25 = ρ_{h₁}(X), con ρ_{h₂}(X) = 2696/125.
- S = 10739/500.
- min_π C(π) = 1073/50, en el orden (0, 23, 22, 24).

**La asignación.** X₁ = (0, 23, 23, 25) y X₂ = (0, −1, 0, −1) en los átomos (0, 22, 23, 24).
- Suma X y es contramonótona en todos los pares.
- Su costo, calculado por la definición, es 1073/50.
- La brecha es min(J, S) − costo = 9/500. ✓

**Prop. 5** (h₃ = min(1, t/ε), con ε = 1/100 y 1/1000).
- J₃ y S₃ no cambian.
- Los pares (1,3) y (2,3) dan ≥ 537/25.
- □⁻ = 1073/50 por el Teorema 2, con (X₁, X₂, 0) contramonótona. ✓

## 6. Fuerza bruta independiente

**n = 2** (script §2).
- Ω con 7 celdas equiprobables y **las 5040 órdenes de celdas**. Para cada orden, el óptimo exacto se toma sobre las asignaciones contramonótonas medibles por celdas.
- Ese óptimo se confirmó con PL (HiGHS) en una muestra.
- La bruta incluye órdenes donde un átomo queda partido en bloques no contiguos, así que pone a prueba la reducción a permutaciones.
- Resultado: en 40 casos al azar, con h cóncavas (algunas con salto en 0), coincide con min_π C(π).
- Al azar no aparecieron brechas. Por eso agregué un caso con brecha en 8 celdas (40320 órdenes), hallado con la fórmula y confirmado por la bruta:
  - la bruta coincide con min_π C(π) = 18.609746, que es < min(J, S) = 18.611436;
  - el orden óptimo es (0, 21, 20, 22), una forma "N".

**n = 3** (script §3).
- 4 celdas equiprobables. X₁ y X₂ recorren todo [−4, 4]⁴ con valores enteros, X₃ = X − X₁ − X₂, y se chequea la contramonotonía de a pares. **No usa Lauzier–Lin–Wang.**
- En 12 casos, la bruta coincide con min{J, S, pares} y nunca queda por debajo.
- **Limitación:** al azar el término de pares no ganó estrictamente en ningún caso. El caso estricto con n = 3 está cubierto sólo por la Prop. 5 exacta.

## 7. Novedad

**Tesis de Ren (2026).** Leí el texto:
- El cap. 3 repite: "challenging, and it is not our focus in this chapter".
- El cap. 2 es el caso homogéneo.
- El cap. 4 trata actitudes mixtas en el problema **sin restricción** de dependencia, con reducción a dos agentes representativos. No es □⁻ con todas las h cóncavas.
- El §6.2 (trabajo futuro) trata estática comparada, equilibrio y átomos finitos, y no menciona este caso.
- **No está resuelto ahí.**

**Consistencia con la fuente.**
- Con h idénticas cóncavas, la subaditividad da J = ρ_h, de acuerdo con el Cor. 1 de la fuente.
- Ninguno de los resultados contradice los de la fuente.

**No revisé** los cuatro trabajos que la citan (OpenAlex). El proyecto los descartó por título y resumen.

## 8. Observaciones menores

1. **Teorema 2:** escribir explícitamente la equivariancia □⁻_{ij}(Y + c) = □⁻_{ij}(Y) + c.
2. **Teorema 3 (e):** la subaditividad de φ_T resume los cuatro casos de "sacar un bloque".
3. **Teorema 1′:** decir explícitamente que un f general puede no ser realizable, y que por eso basta realizar los extremos (la prueba ya lo hace así).
4. **Prop. 4:** dar también ρ_{h₂}(X) = 2696/125, para que se vea que J = min_i ρ_{h_i}(X).
