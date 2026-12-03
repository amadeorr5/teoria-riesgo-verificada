# Auditoría de la nota contra la prueba — proyecto 11 (Liang–Xia–Zou, bienestar de los reaseguradores)

**Fecha:** 2026-12-03. **Autor del trabajo auditado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Auditoría hecha con IA como herramienta, a pedido de Amadeo.

**Archivos comparados**
- Nota: `nota/main.tex` (commit `f384f7c`).
- Prueba: `TEOREMA.md` (commit `eb4d20b`), `README.md`, `lean/Bienestar.lean` (sin cambios desde `9764dd4`).
- Revisión: `revision.md`.

## Resultado: sin discrepancias

No encontré ninguna afirmación de la nota que sea más fuerte que lo probado o revisado, ni distinta de ello. Chequeé lo siguiente:

- **Fórmulas, recalculadas con sympy** (script mínimo, fuera del repo). Las tres son identidades exactas:
  - la identidad del cuadrado perfecto (Prop. `prop:square`: r − m = a²δ(tE − N)²/(2BD²C));
  - ∂_kφ = −xP₁/E²;
  - ∂_x(φ/x) = −P₂/E², con los P₁ y P₂ escritos en la nota.
- **Diferencia entre (closed2) y la fórmula impresa (P):** σ²δ₀δᵢ²(δ₀ − 1)(θⱼ − λⱼθᵢ)²/(2D²)(T − t). La recalculé a mano y coincide con TEOREMA.md:24 y revision.md:28.
- **Números de §5, recalculados** (equilibrios por iteración de punto fijo):
  - δ = (5, 4, 6), λ₂ = 0,7: f₁*/(σ²(T−t)) = −0,664 en λ₁ = 0,05 y −0,063 en λ₁ = 1;
  - δ = (0,2, 1, 1), λ₂ = 0,5: (P) baja de 0,00777 a 0,00483 y la forma cerrada sube de −0,00323 a −0,00191.
  Todos coinciden.
- **Correcciones pedidas en revision.md:77–79**, todas aplicadas:
  - las Figs. 12–13 se calcularon con la fórmula impresa (l. 48 y 183);
  - el ≈ 30 % se da con la distribución de muestreo y con el 2 % alternativo (l. 186);
  - la anomalía de f₂* en la Fig. 13 (l. 183);
  - la observación sobre el significado de "welfare" (Remark, l. 175–177).
- **Hipótesis del Teorema:** δ's y λ's positivos, cualquier par de equilibrios con cargas positivas, sin λ₁λ₂ < 1. Coinciden con TEOREMA.md:46–65 y con `equilibrio_decrece` y `bienestar_decrece`.
- **Afirmaciones sobre Lean:** nombres de teoremas existentes, axiomas estándar, σ = 1, monotonías como desigualdades entre valores (`phi_strictMono_x`, etc.), y lo que queda fuera (modelo, HJB, identificación f_i* = σ²(T−t)m_i). El toolchain y la revisión de Mathlib coinciden con `lake-manifest.json`, y el commit `9764dd4` existe.
- **Novedad:** "eight works citing … judging by their titles", con la salvedad de búsqueda no exhaustiva. Coincide con TEOREMA.md:82.
- **Autoría y declaración de IA:** cumplen la regla 9.

## Correcciones requeridas

Ninguna obligatoria. Dos puntos que no pude resolver con los archivos del repo (ver el informe):
- l. 144: "(i) is shown in the proof of [LXZ, Theorem 3.3]". El repo no registra esa afirmación sobre el paper. La monotonía (i) está probada de forma independiente en Lean (`phi_strictMono_x`), así que no afecta la corrección; sólo la atribución.
- La nota ubica la fórmula impresa de f_i* en la "Section 4.2" de [LXZ]. El HTML de arXiv que consulté pone (4.1)–(4.2) y las Figs. 12–13 en §4.2, pero revision.md:5 habla de "§4.3 (ec. (4.1)–(4.2) y Figs. 12–13)". Conviene confirmarlo contra el PDF de la versión aceptada.
