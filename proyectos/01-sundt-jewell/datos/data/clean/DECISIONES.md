# Decisiones de limpieza — freMTPL2freq (2026-11-30)

**Script:** `scripts/02_limpiar_freMTPL2freq.py`. Lee el crudo, verifica su SHA-256 y escribe acá.
**Pregunta:** ¿la ley de la cantidad de siniestros por póliza en un período fijo es compatible con la clase (a,b,0), y con cuál de sus miembros?
Las reglas se fijaron **después del perfilado y antes de mirar el diagnóstico**.

## Reglas

| # | Regla | Motivo | Filas afectadas | Alternativa descartada | Efecto en el resultado |
|---|---|---|---|---|---|
| R1 | Muestra principal: pólizas con exposición en $[0{,}99;\ 1{,}01]$ años | La clase (a,b,0) describe la ley de un conteo en un **período fijo**. Con exposiciones distintas, la muestra mezcla leyes distintas: un mismo $\lambda$ anual da Poisson($\lambda e_i$) por póliza, y eso por sí solo infla la sobredispersión aparente. | Quedan 170.179 de 677.991; salen 507.812 (75 %) | (a) Usar todas las pólizas: mezcla de exposiciones, sesgo hacia la sobredispersión. (b) Exposición exactamente 1: 168.116 filas. | Se corre con las tres muestras (sensibilidad). |
| R2 | Se marca `claimnb_sospechoso` si `ClaimNb ≥ 5`; no se borra | En el crudo hay casos imposibles en la práctica: 11 siniestros en 0,08 años, 16 en 0,33. Hay un hueco claro después de 4. En la muestra principal queda **una sola** póliza: 5 siniestros con exposición 1. | 1 en la muestra principal; 8 en el crudo | Borrar o topear en 4, que parece ser la práctica en la literatura sobre este dataset *[VERIFICAR fuente]*. | Se corre con y sin esa póliza. |
| R3 | `ClaimNb` se pasa de float a entero tras verificar que todos son enteros | Tipo correcto | 0 cambios de valor | — | Ninguno |
| R4 | Exposición > 1,01 (1.224 pólizas): fuera de la muestra principal por R1; no se corrige | No es necesariamente un error (pólizas de más de un año), pero no es un período fijo de un año | Incluidas en R1 | Topear a 1 | Ninguno en la muestra principal |

No hay faltantes en ninguna columna, ni duplicados de `IDpol`.

## Flujo de la muestra

| Paso | Filas | Nota |
|---|---|---|
| Crudo | 677.991 | 26.444 siniestros |
| Exposición en [0,99; 1,01] (R1) | 170.179 | salen 507.812 pólizas de exposición parcial o mayor a 1,01 |
| Sin `ClaimNb ≥ 5` (R2, solo sensibilidad) | 170.178 | sale 1 póliza |

## Tabla de frecuencias, muestra principal

| n | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| pólizas | 161.245 | 8.522 | 400 | 11 | 0 | 1 |

## Limitaciones para la pregunta

- **Heterogeneidad entre pólizas.** Aun con exposición fija, las pólizas difieren en conductor, vehículo y zona. Una mezcla de Poisson con medias distintas es sobredispersa: si la mezcla es Gamma, da exactamente una binomial negativa. El diagnóstico va a describir la **ley marginal de la cartera**, no la de una póliza.
- **Selección por R1.** Las pólizas de año completo pueden diferir de las de vigencia parcial: renovaciones contra altas y bajas. La muestra principal no representa a toda la cartera.
- **La cola casi no tiene datos.** Para $n \ge 3$ hay 12 pólizas, así que el gráfico diagnóstico solo es informativo en $n = 1, 2, 3$.

## Diccionario de `polizas.csv.gz`

| Variable | Definición | Unidad | Tipo | Origen |
|---|---|---|---|---|
| IDpol | Id de la póliza | — | texto | crudo |
| ClaimNb | Siniestros en el período de exposición | conteo | entero | crudo (R3) |
| Exposure | Exposición | años | real | crudo |
| anual | Exposición en [0,99; 1,01] | — | bool | R1 |
| anual_exacta | Exposición = 1 | — | bool | R1, alternativa |
| claimnb_sospechoso | ClaimNb ≥ 5 | — | bool | R2 |
