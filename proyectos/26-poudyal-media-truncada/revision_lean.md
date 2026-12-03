# Revisión de `lean/ConjeturaCompleta.lean`

**Fecha:** 2026-12-03. **Autor del trabajo revisado:** Amadeo Rodríguez Ribas (FCE-UBA, ORCID 0009-0006-9363-9605). Revisión hecha con IA como herramienta, a pedido de Amadeo; el revisor es un agente de IA independiente.

**Objeto:** `lean/ConjeturaCompleta.lean`, commit `c8215f6`, con sha256 `653b1c24c7d7b92c91e6164f97558fd549e813aecc00d6dcc22e9ed44ff22fff`. La comparación es con `PRUEBA.md` (Lema 1, Corolario 2) y con la fuente: el TeX de arXiv:2401.14593v4, `gMTuM_ArXiv.tex` del 22/02/2024, ec. `eqn:gTt1` (l. 733 del TeX), definiciones en las l. 302–307 y 636–681.

**Reproducir:** `sh proyectos/26-poudyal-media-truncada/experimentos/revision_lean.sh`, desde la raíz del repo.
- El script compila el original tal cual. Después compila una copia temporal con `experimentos/revision_lean_extra.lean` agregado al final, sin tocar el original.
- La salida está en `experimentos/revision_lean_salida.txt`.
- Versión: Lean 4.36.0 con la Mathlib de `lake-manifest.json`.

## Veredicto

**Correcto.** El archivo compila sin errores ni `sorry`; tarda alrededor de 1 min 15 s. `conjetura_1` formaliza literalmente la fórmula (gTt1) del paper para la exponencial, con las convenciones de índices correctas. Sus hipótesis son exactamente las del Corolario 2 de `PRUEBA.md`. El enunciado de Lean es incluso algo más general, porque no pide $c_0=0$ ni bordes no negativos.

## 1. Compilación y axiomas

- `lake env lean proyectos/26-poudyal-media-truncada/lean/ConjeturaCompleta.lean` da exit 0, sin mensajes.
- `grep` no encuentra `sorry`, `admit`, `axiom` ni `native_decide`.
- `#print axioms`, sobre la copia, da para los tres teoremas sólo `[propext, Classical.choice, Quot.sound]`:

| teorema | axiomas |
|---|---|
| `conjetura_1` | `propext, Classical.choice, Quot.sound` |
| `num_eq` | `propext, Classical.choice, Quot.sound` |
| `den_eq` | `propext, Classical.choice, Quot.sound` |

## 2. ¿Es literalmente la (gTt1) del paper?

**La fuente.**
- Bordes: $0=c_0<c_1<\dots<c_m$, con $c_{m+1}=\infty$.
- Ventana: $c_0\le c_{l-1}<t\le c_l\le c_r<T\le c_{r+1}\le c_m$.
- Pesos de interpolación:
  - $A_1=\frac{c_l-t}{c_l-c_{l-1}}$ y $B_1=\frac{t-c_{l-1}}{c_l-c_{l-1}}$;
  - $A_2=\frac{c_{r+1}-T}{c_{r+1}-c_r}$ y $B_2=\frac{T-c_r}{c_{r+1}-c_r}$.
- Coeficientes: $u_l=\frac{c_l^2-t^2}{2(c_l-c_{l-1})}$, $v_i=\frac{c_i+c_{i-1}}2$ y $z_r=\frac{T^2-c_r^2}{2(c_{r+1}-c_r)}$.
- La ecuación:
$$g_{tT}(\theta)=\frac{u_lP_l+\sum_{i=l+1}^rv_iP_i+z_rP_{r+1}}{A_2p_r+B_2p_{r+1}-A_1p_{l-1}-B_1p_l}.$$
- Para la exponencial, la versión comentada en el mismo TeX da $P_i=e^{-c_{i-1}/\theta}-e^{-c_i/\theta}=F(c_i)-F(c_{i-1})$ y $p_i=1-e^{-c_i/\theta}=F(c_i)$.

**Lean.** Usa $l=j+1$ y $r=j+1+d$ con $d\in\mathbb N$, lo que codifica $r\ge l$, que la fuente da por $c_l\le c_r$. También usa `F θ x = 1 - exp(-x/θ)`. Cotejé término a término:

| término de la fuente | Lean (`numPaper` / `denPaper`) | ¿igual? |
|---|---|---|
| $u_lP_l$ | `(c (j+1)^2 - t^2) / (2*(c (j+1) - c j)) * (F θ (c (j+1)) - F θ (c j))` | sí |
| $\sum_{i=l+1}^{r}v_iP_i$ | `∑ i ∈ Ico (j+2) (j+d+2), (c i + c (i-1))/2 * (F θ (c i) - F θ (c (i-1)))`: $i$ va de $j+2=l+1$ a $j+d+1=r$; con $d=0$ es vacía, como en la fuente con $r=l$; `i-1` no trunca porque $i\ge2$ | sí |
| $z_rP_{r+1}$ | `(T^2 - c (j+1+d)^2) / (2*(c (j+1+d+1) - c (j+1+d))) * (F θ (c (j+1+d+1)) - F θ (c (j+1+d)))` | sí |
| $A_2p_r+B_2p_{r+1}$ | `(c (r+1) - T)/(c (r+1) - c r) * F θ (c r) + (T - c r)/(c (r+1) - c r) * F θ (c (r+1))` | sí |
| $-A_1p_{l-1}-B_1p_l$ | `- (c l - t)/(c l - c j) * F θ (c j) - (t - c j)/(c l - c j) * F θ (c l)` | sí |

`gPaper` es el cociente `numPaper / denPaper`. Como `conjetura_1` prueba que los denominadores son positivos (`hS` junto con `den_eq`), la división de Lean, con $x/0=0$, no interviene.

**Lema 1 (`num_eq`, `den_eq`).** Son identidades exactas: numerador y denominador son $\sum_{k<d+2}\text{peso}_k\cdot\text{medio}_k$ y $\sum_k\text{peso}_k$. Los trozos son $[t,c_l]$, $[c_{l+k-1},c_{l+k}]$ y $[c_r,T]$, con fracciones $\alpha_0=A_1$, $1$ y $\alpha_{d+1}=B_2$. Las únicas hipótesis son que $c_l-c_{l-1}$ y $c_{r+1}-c_r$ no se anulen. Coincide con `PRUEBA.md` §1.

## 3. Hipótesis de `conjetura_1` frente al Corolario 2

| Corolario 2 / fuente | `conjetura_1` |
|---|---|
| bordes estrictamente crecientes | `hc : StrictMono c` |
| $c_{l-1}<t\le c_l$ | `ht : c j < t`, `ht' : t ≤ c (j+1)` |
| $c_r<T\le c_{r+1}$ | `hT : c (j+1+d) < T`, `hT' : T ≤ c (j+1+d+1)` |
| $t<c_l$ o $r>l$ (corta al menos dos grupos) | `hdos : t < c (j+1) ∨ 1 ≤ d` |
| $\theta<\theta'$ en $(0,\infty)$ ⇒ $g(\theta)<g(\theta')$ | `0 < θ`, `θ < θ'`, conclusión `gPaper … θ < gPaper … θ'` |
| $c_0=0$, $c_{r+1}\le c_m$ | no se piden (ver abajo) |

Las dos hipótesis de la última fila son innecesarias en Lean, por dos razones:
- `c` es cualquier sucesión estrictamente creciente de reales. Los bordes $c_0=0<\dots<c_m$ del paper se extienden a una sucesión así, por ejemplo con $c_{m+k}=c_m+k$.
- La fórmula sólo usa $c_{l-1},\dots,c_{r+1}$, y como $r+1\le m$ los valores agregados no intervienen.

Por lo tanto, todo caso del paper con $c_{r+1}\le c_m$ es una instancia de `conjetura_1`.

**Caso borde, ahora en Lean.** Para mostrar que la hipótesis `hdos` es necesaria, probé en la copia `borde_constante`: con $t=c_l$ y $d=0$ ($r=l$), $g\equiv(c_l+T)/2$ para todo $\theta>0$, con los mismos tres axiomas estándar. Confirma formalmente lo que dicen `PRUEBA.md:52` y `:92`: ahí la Conjetura 1, tomada literalmente, no vale. El lema está en `experimentos/revision_lean_extra.lean` y no en el archivo del proyecto. El autor puede agregarlo si quiere.

## 4. Qué cubre y qué no

- **Cubre:** todo el enunciado del Corolario 2 para la exponencial, con la fórmula del paper literal y con el Lema 1 incluido. Además, sin costo extra, cubre bordes reales cualesquiera estrictamente crecientes.
- **Último grupo abierto ($T>c_m$): no lo cubre.** Ahí la ojiva del paper es la $F$ verdadera en $(c_m,\infty)$ y no una interpolación lineal; en Lean todo trozo final es lineal hasta un borde finito $c_{r+1}$. El paper excluye este caso por $c_{r+1}\le c_m$. El argumento de `PRUEBA.md:112` (orden de razón de verosimilitud) es sólo en papel, un esbozo sin revisión propia.
- **$t=0$: no lo cubre literalmente.** Con $c_0=0$, la condición $c_{l-1}<t$ excluye $t=0$ de los índices de la fuente, y también de los de Lean. Hay un camino que **no** está formalizado: agregar un borde ficticio $c_{-1}<0$ y tomar $l$ con $c_l=0=t$. Entonces $u_l=0$, $A_1=0$ y $p_l=F(0)=0$, así que el borde ficticio no entra en la fórmula. Así `conjetura_1` con `hdos` por la rama $1\le d$ daría el caso $t=0$, $T>c_1$; con $T\le c_1$, $g$ es constante. Como Lean admite bordes negativos, la instancia existe, pero falta escribir que esa expresión es la que el paper usa para $t=0$. Hoy el caso $t=0$ queda cubierto sólo por la forma de mezcla en papel (`PRUEBA.md:10`).
- **Otras familias MLR (Teorema 1 general): no.** Lean sólo trata la exponencial. `tp2_exp` usa el valor medio de Cauchy y no la MLR general.

## 5. Observaciones menores (no bloquean)

1. El docstring de `conjetura_1` dice "si la ventana no está contenida en un solo grupo". La hipótesis formal es la correcta (`t < c (j+1) ∨ 1 ≤ d`), pero conviene escribir "si la ventana corta al menos dos grupos en longitud positiva", porque con $t=c_l$, $r=l$ la ventana $[c_l,T]$ toca el borde de dos grupos cerrados.
2. `PRUEBA.md:132` y la nota dicen que el enunciado completo está en Lean "para la exponencial". Con esta revisión eso queda respaldado. Conviene agregar que no cubre el último grupo abierto ni $t=0$, por los motivos de §4.
3. Si se quiere, se puede agregar `borde_constante` al archivo, como prueba formal de que la hipótesis de dos grupos es necesaria.

## Correcciones requeridas

Ninguna en el código Lean. Las de redacción:
1. Docstring de `conjetura_1`: "corta al menos dos grupos en longitud positiva".
2. `PRUEBA.md` §4 y la nota: decir que lo verificado en Lean excluye el último grupo abierto y el caso $t=0$; el último, salvo por el borde ficticio de §4, que no está escrito.
3. `revision.md` sólo cubría `ConjeturaPoudyal.lean`. Este archivo completa la revisión de la parte Lean. El hallazgo medio de la auditoría de la nota, "Lean de `ConjeturaCompleta.lean` sin revisar", queda resuelto.
