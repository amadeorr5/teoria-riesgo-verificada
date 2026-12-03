# Auditoría de la nota contra la prueba — Proyecto 08

Fecha: 2026-12-03.

Archivos comparados:
- `nota/main.tex` (commit d34a638), con `nota/refs.bib`.
- `TEOREMA.md` (commit d34a638), `README.md`.
- `revision.md`, `revision_2.md`, `revision_3.md`, `revision_4.md`, `revision_5.md`.
- Salidas de los certificados: `experimentos/exp12_salida.txt`, `exp14_salida.txt`, `exp19_salida.txt`, `exp20_salida.txt`.

## Qué se revisó y está bien

- Enunciados de la Proposición de signos, el Corolario de la fase 1, el Lema de fronteras, los Lemas A y B y el Teorema principal (a)–(c). Coinciden con TEOREMA §1, §4, §7, §8, §9 y §10.
- Hipótesis $|\theta_i|<1$ y la exclusión de $\sigma=-2$.
- $\beta=2/|\sigma|-1$, $\rho_T\in(-\tfrac15,-0{,}1165)$, $E\le-0{,}0353$ ($=-0{,}1835+0{,}1482$) y la cota de $w$ del Lema C.
- Corrección R6: el supremo es $\approx1{,}0197$ con $w\approx0{,}542$. Está aplicada.
- Forma cerrada de $M_3(t)$ y su valor en $t=1$. Recalculé a mano los coeficientes en $t=1$.
- Tabla de valores y del LP, valores de $\theta=-1$, ejemplo 1 ($\rho_T$, $\kappa_b$, masa del bloque, $I_i$, 14 dígitos) y ejemplo 2 (cruce racional, $g(-1,1,-1)\ge0{,}194$).
- Las cajas de exp19, exp20, exp12 y exp14 coinciden con las salidas: 478 y 29 464; 7475; 577 y 576; 128.
- $g(1,1,1)\ge1{,}0413$ coincide con `exp12_salida.txt` (1,04136), ya corregido tras la revisión 3, T.4.
- Precisión de los intervalos: dps ≥ 25 en todos los scripts. Versiones del entorno: mpmath 1.3.0, Python 3.12, SciPy 1.18, SymPy 1.14. Los scripts están en el commit f7b5e25 citado, que contiene el exp12 corregido.
- Lean: la carpeta `lean/` está vacía, y la nota dice correctamente que no hay nada formalizado.
- Créditos (Blier-Wong–Chen, BCRV, Wang–Wang 2011/2016, Jeroslow) y novedad marcada como "non-exhaustive". Autoría, afiliación y ORCID correctos.

## Hallazgos

| # | Líneas .tex | Qué dice la nota | Qué dicen la prueba o la revisión | Tipo | Severidad |
|---|---|---|---|---|---|
| 1 | 55, 70 | "We obtain the exact optimal couplings, and the values $0.1845335\ldots$ and $0.2398547335\ldots$"; "the exact values for the two examples of [BWC] have not been described before" | TEOREMA.md:254: "El número 0,1845335 es numérico (cuadratura); la estructura y la optimalidad están certificadas". Para el ejemplo 1 no hay forma cerrada: el valor es una integral evaluada numéricamente. Sólo el ejemplo 2 tiene forma cerrada (Teorema de la familia $t$). | falta salvedad | media |
| 2 | 177 | "with $\beta\sigma=\lvert\sigma\rvert-2\ge-1$, so the block always satisfies Corollary [quarter]" | TEOREMA.md:375: además hace falta que las otras tres sumas reescaladas sean $\ge-\beta\ge-1$, lo que usa el marco normalizado (revision_4.md:65, ítem 7.7). La nota verifica sólo una de las cuatro desigualdades del corolario. | falta salvedad | baja |
| 3 | 321 | "The value extends by continuity, but the structure is proved only for $\theta=(-1,-1,-1)$ … and $\theta=(1,-1,0)$" | En la fase 1 el Corolario (nota l. 105, TEOREMA.md:191) vale con $\lvert\theta_i\rvert\le1$, bordes incluidos. Por ejemplo, $(1,0,0)$ tiene $\sigma=-1$ y la estructura está probada. La frase sólo es cierta para los bordes en las fases 2 y 3. | distinto | baja |
| 4 | 169 (también 160) | Fase 3: "A dual certificate is $\varphi_i'(x)=P/x$ at the leg points" | En $\rho=0$ el punto alto es $r_i=0$ con $P=0$, y $P/x$ es $0/0$. TEOREMA.md:235 (corrección T.3) usa $\varphi_i'(0)=l_jl_k$, y revision_5.md:73 escribe $a_ja_k$ en las patas derechas ("regular en ρ = 0"). | distinto | baja |
| 5 | 181 | "$\rho\to0$, which Lemma [A] rules out because it would force $K=-\tfrac12-\tfrac\sigma4<0$" | TEOREMA.md:424: el Lema A da $K>0$ en $\rho=0$, y es el conteo de masas $\sum M_i=\tfrac32+\tfrac\sigma4$ el que da $K=-\tfrac12-\tfrac\sigma4<0$. Lo que da la contradicción es combinar las dos cosas. La nota atribuye al Lema A el valor negativo. | distinto | baja |
| 6 | 307, 311–312 | Tabla de métodos: "example 5.1", "example 5.2" | Es la numeración interna de TEOREMA §5. En la nota los ejemplos están en la sección de ejemplos ("First example" y "Second example"), y "5.1" y "5.2" no están definidos. | número | baja |
| 7 | 328 vs 40 | "All results, proofs and references were reviewed by the author" | El recuadro de la l. 40 dice "DRAFT pending the author's reading". Hoy la afirmación de la declaración no es cierta. Hay que mantenerla sólo después de la lectura de Amadeo. | autoría | baja |

## Correcciones requeridas

1. l. 55 y 70: decir que las estructuras y la optimalidad están probadas, que el valor del ejemplo 2 tiene forma cerrada y que el del ejemplo 1 es una evaluación numérica (14 dígitos) de una fórmula exacta. Quitar "exact values" o precisarlo.
2. l. 177: agregar que las otras tres sumas reescaladas son $\ge-\beta\ge-1$ en el marco normalizado.
3. l. 321: restringir la frase a los bordes de las fases 2 y 3; en la fase 1 los bordes están cubiertos por el Corolario.
4. l. 160/169: definir $\varphi_i'$ en las patas derechas como $a_ja_k$ (o $l_jl_k$), regular en $\rho=0$, en lugar de $P/x$.
5. l. 181: atribuir $K=-\tfrac12-\tfrac\sigma4$ al conteo de masas y $K>0$ al Lema A.
6. l. 307 y 311–312: renombrar "example 5.1/5.2" según la nota.
7. Declaración de IA: dejar "reviewed by the author" para después de la lectura de Amadeo.
