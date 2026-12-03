# Intentos — 09 AFPO y orden convexo

## Intento 1 (2026-12-02): lectura exacta del paper
- Bajé la fuente LaTeX de arXiv:2303.05421 (v2, 09/07/2023). Fijé las definiciones: Def. 2.2 (AFPO), Teo. 2.3 (Borch), Cor. 2.4, Def. 5.1 (≤_cx), **Conj. 5.3**, **Prop. 5.4** (potencias con σ_2 = 2σ_1, Gamma) y Apéndice A (fórmula cerrada h_2 = √(as + (a/2)²) − a/2).
- Hallazgo lateral: los ejemplos del paper no cumplen sus propios Supuestos 2.1–2.2 (pérdidas acotadas, Inada en max X_i). La prueba de la Prop. 5.4 sólo trata al participante 2.

## Intento 2 (2026-12-02): reconstrucción del ejemplo del radar
- `exp01`, con 50 dígitos y bisección: σ = (1, 3), E X_1 = 3,476. Da λ = 497,17 y λ̃ = 677,64; min h_2(S) = 2,948445 < min h̃_2(S̃) = 2,961664. **Confirmado [N].**
- Diagnóstico: S y S̃ comparten el mínimo (3) y el peso sube (λ̃ > λ), así que h̃_2 > h_2 en todos lados. Esto lleva directo al Teorema 2.

## Intento 3 (2026-12-02): contraejemplo exacto en racionales
- Idea: con σ = (1, 2) y a = 1, los átomos s = u² + u dan h_2 = u entero. Para ã se busca una raíz racional en dos átomos (que el discriminante sea un cuadrado), con S en 3 átomos y S̃ en 2 con los mismos extremos (`exp00_busqueda.py`; 192 candidatos).
- Elegido: S ∈ {2, 12, 72} con (1/4, 7/10, 1/20), S̃ ∈ {2, 72} con (17/20, 3/20), ã = 25/12. Falla para **los dos** participantes (exp02, exacto).

## Intento 4 (2026-12-02): Lean
- `lean/Contraejemplo.lean`:
  - la regla cerrada cumple Borch, y es la única raíz no negativa;
  - h_2 es estrictamente creciente en a, lo que da la unicidad de los pesos;
  - justicia actuarial;
  - S ≤_cx S̃ para toda φ convexa;
  - no vale ≤_cx para h_1 ni para h_2.
- Compiló al primer intento; sólo se cambiaron dos `push_neg` deprecados. Axiomas estándar.

## Intento 5 (2026-12-02): cuándo vale
- Teorema 2 [D]: obstrucción por los extremos compartidos del soporte. Teorema 3 [D]: para n = 2 y v en [0, ∞), la conjetura vale para todos los pools ⇔ CRRA con el mismo σ.
- §3 [D]: versión que cumple los Supuestos 2.1–2.2 al pie de la letra, modificando v_i' arriba de 65.
- Corolario 2' y `exp04`: también falla en el esquema de la §5.3 del paper (dispersar sólo X_2, independiente).
- `exp03`: la Prop. 5.4 (Gamma) se ve bien numéricamente para los dos participantes. Queda abierta [C] la versión con soportes [0, ∞).

## Intento 6 (2026-12-02): novedad
- OpenAlex: 3 trabajos citan el paper y ninguno trata la Conj. 5.3. Las búsquedas web no muestran resolución. La versión de EAJ no fue legible (login de Springer): pendiente confirmar el enunciado publicado.

## Intento 7 (2026-12-02): correcciones de la revisión (`revision.md`, c3cd387)
- l. 24: aviso de no-ripoff con X_i proporcionales; remite a las leyes conjuntas de §3.
- Teorema 2: monotonía de h_1 en (i) y (ii); existencia de los pesos AFPO explícita.
- Corolario 2': σ = (1, 2).
- Teorema 3: marco explícito (v en [0, ∞), distinto del Supuesto 2.1).
