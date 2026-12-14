import jwt

from app import create_app
from database import produtos_repositorio


def _cabecalho(monkeypatch) -> dict:
    monkeypatch.setenv("JWT_SEGREDO", "segredo-de-teste")
    token = jwt.encode({"sub": "1"}, "segredo-de-teste", algorithm="HS256")
    return {"Authorization": f"Bearer {token}"}


def test_produtos_sem_token_retorna_401(monkeypatch):
    monkeypatch.setenv("JWT_SEGREDO", "segredo-de-teste")
    resposta = create_app().test_client().get("/api/v1/produtos")
    assert resposta.status_code == 401
    assert resposta.get_json()["dados"] is None


def test_produtos_com_token_lista_produtos(monkeypatch):
    monkeypatch.setattr(
        produtos_repositorio, "listar_produtos", lambda: [{"id": 1, "nome": "Caneta"}]
    )
    resposta = create_app().test_client().get(
        "/api/v1/produtos", headers=_cabecalho(monkeypatch)
    )
    assert resposta.status_code == 200
    assert resposta.get_json() == {"dados": [{"id": 1, "nome": "Caneta"}], "erro": None}
