"""
Função para processamento e validação de lotes de eventos,
com detecção de conflitos de horário por recurso.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any


def _parse_iso8601(data_str: str) -> datetime | None:
    """
    Tenta converter uma string ISO 8601 em datetime com timezone UTC.

    Aceita formatos com offset explícito, com 'Z' (UTC) ou datetime naive
    (interpretado como UTC).
    """
    if not isinstance(data_str, str) or not data_str.strip():
        return None

    s = data_str.strip()

    # Substitui 'Z' por '+00:00' para compatibilidade com fromisoformat
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"

    try:
        dt = datetime.fromisoformat(s)
    except (ValueError, TypeError):
        return None

    # Se for naive (sem tzinfo), assume UTC
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    else:
        dt = dt.astimezone(timezone.utc)

    return dt


def processar_lote_eventos(eventos: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    """
    Processa uma lista de eventos, validando, normalizando e detectando
    conflitos de horário por recurso.

    Regras:
    - Descarta eventos sem as 4 chaves obrigatórias (`id`, `recurso`,
      `inicio`, `fim`) ou com valores nulos/vazios.
    - Descarta eventos com datas inválidas ou com `fim <= inicio`.
    - Normaliza `recurso` para minúsculas e sem espaços nas pontas.
    - Agrupa eventos válidos por `recurso`, ordena por `inicio` e
      detecta sobreposições: o evento que começa depois (ou em empate,
      o que aparece depois na lista original) é marcado como conflito
      e removido das comparações futuras. Encostar exatamente (fim ==
      inicio do próximo) não é conflito.

    Args:
        eventos: Lista de dicionários, cada um representando um evento.

    Returns:
        Dicionário com três chaves:
        - "aprovados": eventos válidos e sem conflito (com recurso normalizado).
        - "conflitos": [{"id": str, "motivo": "sobreposicao_horario"}, ...].
        - "invalidos": [{"id": str | None, "motivo": str}, ...].
    """
    CHAVES_OBRIGATORIAS = {"id", "recurso", "inicio", "fim"}

    aprovados: list[dict[str, Any]] = []
    conflitos: list[dict[str, Any]] = []
    invalidos: list[dict[str, Any]] = []

    validos: list[dict[str, Any]] = []

    # --- Fase 1: Validação ---
    for idx, ev in enumerate(eventos):
        if not isinstance(ev, dict):
            invalidos.append({"id": None, "motivo": "item_nao_e_dicionario"})
            continue

        # Verifica chaves obrigatórias
        if not CHAVES_OBRIGATORIAS.issubset(ev.keys()):
            ev_id = ev.get("id")
            invalidos.append(
                {"id": ev_id if isinstance(ev_id, str) else None,
                 "motivo": "chaves_obrigatorias_faltando"}
            )
            continue

        ev_id = ev["id"]
        recurso = ev.get("recurso")
        inicio_str = ev.get("inicio")
        fim_str = ev.get("fim")

        # Valores nulos/vazios
        if not isinstance(ev_id, str) or not ev_id.strip():
            invalidos.append({"id": None, "motivo": "id_invalido_ou_vazio"})
            continue
        if not isinstance(recurso, str) or not recurso.strip():
            invalidos.append({"id": ev_id, "motivo": "recurso_invalido_ou_vazio"})
            continue

        # Parse de datas
        inicio_dt = _parse_iso8601(inicio_str) if isinstance(inicio_str, str) else None
        fim_dt = _parse_iso8601(fim_str) if isinstance(fim_str, str) else None

        if inicio_dt is None:
            invalidos.append({"id": ev_id, "motivo": "data_inicio_invalida"})
            continue
        if fim_dt is None:
            invalidos.append({"id": ev_id, "motivo": "data_fim_invalida"})
            continue

        if fim_dt <= inicio_dt:
            invalidos.append({"id": ev_id, "motivo": "fim_menor_ou_igual_inicio"})
            continue

        # Normaliza recurso
        recurso_normalizado = recurso.strip().lower()

        validos.append({
            "id": ev_id.strip(),
            "recurso": recurso_normalizado,
            "inicio": inicio_dt,
            "fim": fim_dt,
            "_idx": idx,   # índice original para desempate
        })

    # --- Fase 2: Agrupamento e detecção de conflitos ---
    # Agrupa por recurso
    grupos: dict[str, list[dict[str, Any]]] = {}
    for ev in validos:
        grupos.setdefault(ev["recurso"], []).append(ev)

    for recurso_nome, evs in grupos.items():
        # Ordena por (inicio, índice original)
        evs.sort(key=lambda x: (x["inicio"], x["_idx"]))

        fim_ativo: datetime | None = None

        for ev in evs:
            if fim_ativo is not None and ev["inicio"] < fim_ativo:
                # Conflito: o evento atual se sobrepõe ao ativo
                conflitos.append({
                    "id": ev["id"],
                    "motivo": "sobreposicao_horario",
                })
                # Não atualiza fim_ativo; evento conflitante é ignorado
            else:
                # Sem conflito: entra nos aprovados e vira o novo ativo
                aprovados.append({
                    "id": ev["id"],
                    "recurso": ev["recurso"],
                    "inicio": ev["inicio"].isoformat(),
                    "fim": ev["fim"].isoformat(),
                })
                fim_ativo = ev["fim"]

    return {
        "aprovados": aprovados,
        "conflitos": conflitos,
        "invalidos": invalidos,
    }


if __name__ == "__main__":
    from pprint import pprint

    # --- Teste 1: Caso básico do enunciado ---
    print("=== Teste 1: Caso básico ===")
    resultado = processar_lote_eventos([
        {"id": "1", "recurso": "sala_a", "inicio": "2026-01-01T10:00:00Z", "fim": "2026-01-01T11:00:00Z"},
        {"id": "2", "recurso": "sala_a", "inicio": "2026-01-01T10:30:00Z", "fim": "2026-01-01T12:00:00Z"},
        {"id": "3", "recurso": "sala_b", "inicio": "2026-01-01T09:00:00Z", "fim": "2026-01-01T09:30:00Z"},
    ])
    pprint(resultado)
    assert len(resultado["aprovados"]) == 2
    assert len(resultado["conflitos"]) == 1
    assert resultado["conflitos"][0]["id"] == "2"
    assert len(resultado["invalidos"]) == 0

    # --- Teste 2: Encostar exatamente não é conflito ---
    print("\n=== Teste 2: Encostar exatamente (não é conflito) ===")
    resultado = processar_lote_eventos([
        {"id": "a", "recurso": "r1", "inicio": "2026-01-01T10:00:00Z", "fim": "2026-01-01T11:00:00Z"},
        {"id": "b", "recurso": "r1", "inicio": "2026-01-01T11:00:00Z", "fim": "2026-01-01T12:00:00Z"},
    ])
    pprint(resultado)
    assert len(resultado["aprovados"]) == 2
    assert len(resultado["conflitos"]) == 0

    # --- Teste 3: Empate no início (mantém o primeiro) ---
    print("\n=== Teste 3: Empate no início ===")
    resultado = processar_lote_eventos([
        {"id": "x", "recurso": "r1", "inicio": "2026-01-01T10:00:00Z", "fim": "2026-01-01T11:00:00Z"},
        {"id": "y", "recurso": "r1", "inicio": "2026-01-01T10:00:00Z", "fim": "2026-01-01T10:30:00Z"},
    ])
    pprint(resultado)
    assert len(resultado["aprovados"]) == 1
    assert resultado["aprovados"][0]["id"] == "x"
    assert len(resultado["conflitos"]) == 1
    assert resultado["conflitos"][0]["id"] == "y"

    # --- Teste 4: Validação de entradas inválidas ---
    print("\n=== Teste 4: Validação de entradas inválidas ===")
    resultado = processar_lote_eventos([
        {},                                                                     # sem chaves
        {"id": None, "recurso": "r", "inicio": "2026-01-01T10:00:00Z", "fim": "2026-01-01T11:00:00Z"},
        {"id": "e1", "recurso": "r", "inicio": "", "fim": "2026-01-01T11:00:00Z"},
        {"id": "e2", "recurso": "r", "inicio": "xablau", "fim": "2026-01-01T11:00:00Z"},
        {"id": "e3", "recurso": "r", "inicio": "2026-01-01T11:00:00Z", "fim": "2026-01-01T10:00:00Z"},
        {"id": "e4", "recurso": "r", "inicio": "2026-01-01T10:00:00Z", "fim": "2026-01-01T10:00:00Z"},
    ])
    pprint(resultado)
    assert len(resultado["invalidos"]) == 6
    assert len(resultado["aprovados"]) == 0

    # --- Teste 5: Normalização de recurso (maiúsculas, espaços) ---
    print("\n=== Teste 5: Normalização de recurso ===")
    resultado = processar_lote_eventos([
        {"id": "1", "recurso": " SALA_X ", "inicio": "2026-01-01T10:00:00Z", "fim": "2026-01-01T11:00:00Z"},
        {"id": "2", "recurso": "sala_x", "inicio": "2026-01-01T12:00:00Z", "fim": "2026-01-01T13:00:00Z"},
        {"id": "3", "recurso": "SALA_Y", "inicio": "2026-01-01T10:00:00Z", "fim": "2026-01-01T11:00:00Z"},
    ])
    pprint(resultado)
    assert len(resultado["aprovados"]) == 3
    assert resultado["aprovados"][0]["recurso"] == "sala_x"
    assert resultado["aprovados"][1]["recurso"] == "sala_x"
    assert resultado["aprovados"][2]["recurso"] == "sala_y"

    # --- Teste 6: Recursos diferentes não conflitam ---
    print("\n=== Teste 6: Recursos diferentes ===")
    resultado = processar_lote_eventos([
        {"id": "1", "recurso": "sala_a", "inicio": "2026-01-01T10:00:00Z", "fim": "2026-01-01T12:00:00Z"},
        {"id": "2", "recurso": "sala_b", "inicio": "2026-01-01T10:30:00Z", "fim": "2026-01-01T11:00:00Z"},
    ])
    pprint(resultado)
    assert len(resultado["aprovados"]) == 2
    assert len(resultado["conflitos"]) == 0

    # --- Teste 7: Conflito em cadeia ---
    print("\n=== Teste 7: Conflito em cadeia ===")
    resultado = processar_lote_eventos([
        {"id": "a", "recurso": "r1", "inicio": "2026-01-01T10:00:00Z", "fim": "2026-01-01T12:00:00Z"},
        {"id": "b", "recurso": "r1", "inicio": "2026-01-01T11:00:00Z", "fim": "2026-01-01T13:00:00Z"},
        {"id": "c", "recurso": "r1", "inicio": "2026-01-01T12:30:00Z", "fim": "2026-01-01T14:00:00Z"},
    ])
    pprint(resultado)
    assert len(resultado["aprovados"]) == 2  # a e c
    assert len(resultado["conflitos"]) == 1  # b
    assert resultado["conflitos"][0]["id"] == "b"

    # --- Teste 8: Fuso horário com offset ---
    print("\n=== Teste 8: Fuso horário com offset ===")
    resultado = processar_lote_eventos([
        {"id": "1", "recurso": "r1", "inicio": "2026-01-01T10:00:00-03:00", "fim": "2026-01-01T11:00:00-03:00"},
        {"id": "2", "recurso": "r1", "inicio": "2026-01-01T13:00:00Z",     "fim": "2026-01-01T14:00:00Z"},
        {"id": "3", "recurso": "r1", "inicio": "2026-01-01T12:30:00-03:00", "fim": "2026-01-01T13:00:00-03:00"},
    ])
    pprint(resultado)
    # 1: 13h UTC a 14h UTC  /  3: 15h30 UTC a 16h UTC  /  2: 13h UTC a 14h UTC
    # 1 e 2 são o mesmo horário -> empate pela ordem (1 primeiro vence)
    assert len(resultado["aprovados"]) == 2  # 1 e 3
    assert len(resultado["conflitos"]) == 1  # 2 conflita com 1

    # --- Teste 9: Lista vazia ---
    print("\n=== Teste 9: Lista vazia ===")
    resultado = processar_lote_eventos([])
    pprint(resultado)
    assert resultado == {"aprovados": [], "conflitos": [], "invalidos": []}

    # --- Teste 10: Item que não é dicionário ---
    print("\n=== Teste 10: Item não-dicionário ===")
    resultado = processar_lote_eventos(["string_solta"])
    pprint(resultado)
    assert len(resultado["invalidos"]) == 1
    assert resultado["invalidos"][0]["id"] is None
    assert resultado["invalidos"][0]["motivo"] == "item_nao_e_dicionario"

    print("\nTodos os testes passaram!")
