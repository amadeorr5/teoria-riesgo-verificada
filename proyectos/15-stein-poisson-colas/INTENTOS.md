# Proyecto 15: intentos

## Intento 1 (2026-12-03): reformulación, contraejemplo exacto y umbral a la mitad
- Lema 1: C1− > C1+ ⟺ G > 0 ⟺ (⋆), una cota inferior del cociente de Mills superior r en términos del inferior s (que es una suma finita).
- Contraejemplo λ = 3/2, k = 2 en forma cerrada: G = 2,75E − 12,5E², que es < 0 ⟺ e³ < (50/11)². Se puede certificar en Lean con las cotas de exp de Mathlib.
- Prop. 2: la versión corregida vale para k ≥ [(λ+1) + √((5λ+1)(λ+1))]/2, la mitad del umbral de Lu–Tan–Xia. La prueba usa dos términos de r.
- Numérico: `exp01` (equivalencia con la forma del radar y mapa de G), `exp02` (margen de (⋆) con aritmética de 30 dígitos; el primer intento sacaba b = 1 − a y perdía precisión en la cola lejana), `exp03` (contraejemplo y Prop. 2), `exp04` (contra la solución directa de Stein).
- **Pendiente:**
  - (i) Extender la Prop. 2 a la zona de desvíos moderados.
  - (ii) La ventana central con cotas de tipo Ramanujan: el margen tiende a π/2 − 4/3.
  - (iii) Lean del contraejemplo.
  - (iv) Cotejar el umbral de LTX en el paper y leer el survey de Probab. Surveys 2026.
  - (v) No redactar mails a los autores sin el OK de Amadeo.
