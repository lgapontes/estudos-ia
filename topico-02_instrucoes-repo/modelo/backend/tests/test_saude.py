from app import create_app


def test_saude_retorna_ok():
    cliente = create_app().test_client()
    resposta = cliente.get("/api/v1/saude")
    assert resposta.status_code == 200
    assert resposta.get_json()["dados"]["status"] == "ok"