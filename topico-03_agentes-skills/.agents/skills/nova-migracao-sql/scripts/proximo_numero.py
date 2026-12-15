# scripts/proximo_numero.py — imprime o próximo número de migração
import re, pathlib
pasta = pathlib.Path("backend/database/migrations")
numeros = [int(m.group(1)) for f in pasta.glob("V*.sql") if (m := re.match(r"V(\d+)__", f.name))]
print(f"V{(max(numeros) + 1 if numeros else 1):03d}")