"""Limpieza de freMTPL2freq para el diagnóstico de la clase (a,b,0).

Lee data/raw/freMTPL2freq.rda (intocable) y escribe en data/clean/:
  - polizas.csv.gz        una fila por póliza, con indicadores (no se borra nada)
  - conteos_<muestra>.csv tabla de frecuencias n -> cantidad de pólizas, por muestra
  - flujo_muestra.csv     cuadro de flujo de la muestra
Las reglas están en data/clean/DECISIONES.md y se fijaron ANTES de mirar el diagnóstico.

Uso (desde proyectos/01-sundt-jewell/datos):
    ../../../.venv/Scripts/python scripts/02_limpiar_freMTPL2freq.py
"""
import hashlib, json, pathlib
import numpy as np
import pandas as pd
import pyreadr

RAW = pathlib.Path("data/raw/freMTPL2freq.rda")
CLEAN = pathlib.Path("data/clean")
CLEAN.mkdir(parents=True, exist_ok=True)

SHA_ESPERADO = "82c8598513d9fa78226b6c7d271a9940eca4b8083e9e32320a75d377bdfe15a3"
TOL_EXPO = 0.01        # R1: póliza anual si |Exposure - 1| <= 0.01
UMBRAL_SOSPECHA = 5    # R2: ClaimNb >= 5 se marca como sospechoso

sha = hashlib.sha256(RAW.read_bytes()).hexdigest()
assert sha == SHA_ESPERADO, f"El crudo cambió: {sha}"

df = pyreadr.read_r(str(RAW))["freMTPL2freq"][["IDpol", "ClaimNb", "Exposure"]].copy()

# Estructura: tipos correctos
assert np.all(df.ClaimNb == np.round(df.ClaimNb))
df["ClaimNb"] = df.ClaimNb.astype(int)
df["IDpol"] = df.IDpol.astype(str)

# Indicadores (marcar, no borrar)
# R1: comparar contra los límites y no |E-1| <= 0.01, porque 1 - 0.99 = 0.010000000000000009 en coma flotante
df["anual"] = df.Exposure.between(1 - TOL_EXPO, 1 + TOL_EXPO)
df["anual_exacta"] = df.Exposure == 1                              # R1, alternativa
df["claimnb_sospechoso"] = df.ClaimNb >= UMBRAL_SOSPECHA           # R2

muestras = {
    "principal": df.anual,                                  # R1, con sospechosos
    "principal_sin_sospechosos": df.anual & ~df.claimnb_sospechoso,
    "exposicion_exacta_1": df.anual_exacta,
    "todas_las_polizas": pd.Series(True, index=df.index),   # exposición heterogénea: solo como contraste
}

flujo = [("crudo", len(df), "")]
flujo.append(("|Exposure-1| <= 0.01 (R1)", int(df.anual.sum()), f"salen {int((~df.anual).sum())} pólizas de exposición parcial o > 1,01"))
flujo.append(("sin ClaimNb >= 5 (R2, sensibilidad)", int((df.anual & ~df.claimnb_sospechoso).sum()),
              f"sale {int((df.anual & df.claimnb_sospechoso).sum())} póliza"))
pd.DataFrame(flujo, columns=["paso", "filas", "nota"]).to_csv(CLEAN / "flujo_muestra.csv", index=False)

for nombre, m in muestras.items():
    t = df.loc[m, "ClaimNb"].value_counts().sort_index()
    t = t.reindex(range(int(t.index.max()) + 1), fill_value=0)
    t.rename_axis("n").rename("polizas").to_frame().to_csv(CLEAN / f"conteos_{nombre}.csv")

df.to_csv(CLEAN / "polizas.csv.gz", index=False)

# Validaciones que fallan si algo se rompe
assert len(df) == 677_991
assert df.IDpol.is_unique
assert df.ClaimNb.sum() == 26_444
assert (df.ClaimNb >= 0).all() and (df.Exposure > 0).all()
assert int(df.anual.sum()) == 170_179
tot = pd.read_csv(CLEAN / "conteos_todas_las_polizas.csv").polizas.sum()
assert tot == len(df)

print(json.dumps({k: int(v.sum()) for k, v in muestras.items()}, indent=2))
print(pd.read_csv(CLEAN / "flujo_muestra.csv").to_string(index=False))
