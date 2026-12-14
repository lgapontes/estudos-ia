from pathlib import Path

PROIBIDOS = ("sqlalchemy", "django", "peewee")


def test_backend_nao_usa_orm():
    raiz_backend = Path(__file__).resolve().parents[1]
    for arquivo in raiz_backend.rglob("*.py"):
        if ".venv" in arquivo.parts:
            continue
        texto = arquivo.read_text(encoding="utf-8").lower()
        for nome in PROIBIDOS:
            assert f"import {nome}" not in texto, f"{arquivo} importa {nome}"
            assert f"from {nome}" not in texto, f"{arquivo} importa {nome}"