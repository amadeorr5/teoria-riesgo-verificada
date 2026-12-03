#!/bin/bash
# Intento 55: los niveles c = 3..7 completos con un solo método (exp83: R5 + R3, elección por peso primal, hay_mejora acelerada).
cd "$(dirname "$0")"
PY="/c/Users/amade/scratch/Personal/Proyecto Lean/.venv/Scripts/python.exe"
for c in 3 4 5 6 7; do
  MOTOR_R5=exp83_peso SUFIJO=_exp83 PYTHONIOENCODING=utf-8 "$PY" -u exp77_nivel.py $c 3 150 > exp83_nivel_c$c.txt 2>&1
done
echo FIN
