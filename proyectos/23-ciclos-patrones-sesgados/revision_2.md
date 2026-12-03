# Revisión 2: re-certificación exacta independiente de exp07 (L = 2..20)

Fecha: 2026-12-03. Pedido: es el punto opcional 5 de `revision.md`. Hay que reproducir la certificación exacta de `exp07_exacto.py` para L = 11..20 con un método propio que no necesite que D* sea libre de cuadrados.

Script: `experimentos/revision_2.py`. No importa código del proyecto, trabaja en racionales exactos y usó dos procesos: L = 2..18 y L = 19..20.

## Método

Para cada clase (L, B) con al menos dos perfiles se toma un representante X:

1. **El autómata.** M es la matriz transitoria (2L × 2L, con entradas 0 o 1/2) del autómata KMP de X corrido dos veces seguidas. Modela la ley de W₁ + W₂ en p = 1/2. Además α = e₀ y r es el vector de salida.
2. **La fórmula para V.** Por cálculo funcional holomorfo, P(V = v) = αᵀ G(M) Mᵛ r, con G(z) = z^{L−1}/D(z) y D(z) = z^L + (1−z) Σ_{b∈B} 2^b z^{L−b}.
   - Vale porque los autovalores de M están en el disco unidad abierto (M es transitoria) y D no se anula en el disco cerrado (F⁰ = z^L/D es una f.g.p. con D(0) = 2^L ≠ 0).
   - **No usa raíces de D\* ni hace falta que sea libre de cuadrados.**
   - En `revision.py` este método ya coincidió exactamente con la derivada de Win calculada por la cadena producto en los 623 pares de la misma clase con L ≤ 6, y con sumas truncadas.
3. **El cálculo.** D(M) se arma por Horner multiplicando por M, que es rala. Después se resuelve yᵀ D(M) = αᵀ M^{L−1} por eliminación gaussiana en ℚ, y se itera Mᵛ r.
4. **Los pesos.** q_b = P(V = b) + P(V = b−1), y g(perfil) = Σ_{b∈B} 2^b q_b d_b.
5. **Los chequeos, en cada clase:**
   - **g es inyectivo** sobre los perfiles, con igualdad exacta en ℚ;
   - **el orden de g coincide exactamente** con el orden lexicográfico de (d_L, d_{b_k}, …, d_{b_1});
   - los conteos y la separación mínima coinciden con `exp07_salida.txt`.

Los perfiles se enumeran sobre los 2^L patrones con la función de prefijos (KMP).

## Resultado

**L = 2..20 completo**, incluidos L = 19 y 20. El tiempo total fue de unos 2 minutos.

| | exp07 | esta revisión |
|---|---|---|
| Clases con ≥ 2 perfiles | 714 | 714 |
| Perfiles | 8629 | 8629 |
| g inyectivo en todas las clases | sí | **sí** |
| Orden de g = lexicográfico | sí | **sí** |
| Separación mínima (L = 20) | 1,788·10⁻⁶ | 1,7881·10⁻⁶ |

Los conteos por L y las separaciones mínimas coinciden con exp07 en todos los L, al 0,1 % (son 4 cifras impresas).

De paso, la monotonía del **Lema Q** (P(V = v) no decreciente en 0 ≤ v ≤ L) vale en todas las clases con ≥ 2 perfiles hasta L = 20. Ésas son las únicas que importan para el teorema.

## Consecuencia

El Paso 3 de `PRUEBA.md`, la certificación exacta para L ≤ 20, queda **reproducido en forma independiente**, con un método que no depende de que D* sea libre de cuadrados. Junto con:
- el Paso 1 (Prop. 48 y Lema 49 del paper);
- el Paso 2 (fórmula de orden 1, verificada en `revision.py`);
- el Lema C (`revision.py`);
- y el Lema Q′ para L ≥ 19 (`revision_lema_q.md`),

el teorema para todo L ya no tiene piezas sin verificar de forma independiente.

## Salida de `revision_2.py`
```
OK  L=2: 1 clases con >=2 perfiles, 2 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 2.1440e+00 (exp07: (1, 2.144)); Lema Q (monotonía en [0,L]): True; [0s enumerar, 0s exacto]
OK  L=3: 3 clases con >=2 perfiles, 6 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 1.2728e+00 (exp07: (3, 1.273)); Lema Q (monotonía en [0,L]): True; [0s enumerar, 0s exacto]
OK  L=4: 3 clases con >=2 perfiles, 9 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 1.1192e-01 (exp07: (3, 0.1119)); Lema Q (monotonía en [0,L]): True; [0s enumerar, 0s exacto]
OK  L=5: 6 clases con >=2 perfiles, 18 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 5.9174e-02 (exp07: (6, 0.05917)); Lema Q (monotonía en [0,L]): True; [0s enumerar, 0s exacto]
OK  L=6: 7 clases con >=2 perfiles, 26 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 3.0433e-02 (exp07: (7, 0.03043)); Lema Q (monotonía en [0,L]): True; [0s enumerar, 0s exacto]
OK  L=7: 10 clases con >=2 perfiles, 42 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 1.5426e-02 (exp07: (10, 0.01543)); Lema Q (monotonía en [0,L]): True; [0s enumerar, 0s exacto]
OK  L=8: 12 clases con >=2 perfiles, 61 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 7.3102e-03 (exp07: (12, 0.00731)); Lema Q (monotonía en [0,L]): True; [0s enumerar, 0s exacto]
OK  L=9: 17 clases con >=2 perfiles, 94 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 3.7767e-03 (exp07: (17, 0.003777)); Lema Q (monotonía en [0,L]): True; [0s enumerar, 1s exacto]
OK  L=10: 20 clases con >=2 perfiles, 127 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 1.8912e-03 (exp07: (20, 0.001891)); Lema Q (monotonía en [0,L]): True; [0s enumerar, 1s exacto]
OK  L=11: 27 clases con >=2 perfiles, 180 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 9.6083e-04 (exp07: (27, 0.0009608)); Lema Q (monotonía en [0,L]): True; [0s enumerar, 1s exacto]
OK  L=12: 29 clases con >=2 perfiles, 241 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 4.5772e-04 (exp07: (29, 0.0004577)); Lema Q (monotonía en [0,L]): True; [0s enumerar, 2s exacto]
OK  L=13: 37 clases con >=2 perfiles, 338 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 2.4220e-04 (exp07: (37, 0.0002422)); Lema Q (monotonía en [0,L]): True; [0s enumerar, 3s exacto]
OK  L=14: 46 clases con >=2 perfiles, 439 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 1.1825e-04 (exp07: (46, 0.0001182)); Lema Q (monotonía en [0,L]): True; [0s enumerar, 5s exacto]
OK  L=15: 57 clases con >=2 perfiles, 586 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 5.9127e-05 (exp07: (57, 5.913e-05)); Lema Q (monotonía en [0,L]): True; [1s enumerar, 8s exacto]
OK  L=16: 61 clases con >=2 perfiles, 742 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 2.8610e-05 (exp07: (61, 2.861e-05)); Lema Q (monotonía en [0,L]): True; [1s enumerar, 11s exacto]
OK  L=17: 75 clases con >=2 perfiles, 976 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 1.5020e-05 (exp07: (75, 1.502e-05)); Lema Q (monotonía en [0,L]): True; [2s enumerar, 16s exacto]
OK  L=18: 86 clases con >=2 perfiles, 1220 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 7.5102e-06 (exp07: (86, 7.51e-06)); Lema Q (monotonía en [0,L]): True; [4s enumerar, 18s exacto]
RESULTADO L=2..18: TODO OK (497 clases, 5107 perfiles)
OK  L=19: 102 clases con >=2 perfiles, 1576 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 3.6955e-06 (exp07: (102, 3.695e-06)); Lema Q (monotonía en [0,L]): True; [10s enumerar, 33s exacto]
OK  L=20: 115 clases con >=2 perfiles, 1946 perfiles; g inyectivo: True; orden = lexicográfico: True; sep. mínima 1.7881e-06 (exp07: (115, 1.788e-06)); Lema Q (monotonía en [0,L]): True; [17s enumerar, 24s exacto]
RESULTADO L=19..20: TODO OK (217 clases, 3522 perfiles)
```
