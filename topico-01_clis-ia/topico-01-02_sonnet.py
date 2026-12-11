"""Processamento de lotes de eventos com validação e detecção de conflitos."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

CAMPOS_OBRIGATORIOS: tuple[str, ...] = ("id", "recurso", "inicio", "fim")


def _parse_iso(valor: str) -> datetime:
    """Converte uma string ISO 8601 em ``datetime`` com fuso horário.

    O sufixo ``Z`` é aceito. Datas sem fuso são tratadas como UTC, permitindo
    comparar valores com e sem fuso sem ``TypeError``.

    Raises:
        ValueError: se a string não for uma data ISO 8601 válida.
    """
    texto = valor.strip()
    if texto[-1:] in ("Z", "z"):
        texto = texto[:-1] + "+00:00"
    dt = datetime.fromisoformat(texto)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def _validar(evento: Any) -> tuple[dict[str, Any] | None, datetime | None, datetime | None, str]:
    """Valida um evento.

    Returns:
        Tupla ``(evento_normalizado, inicio, fim, motivo)``. Em caso de
        rejeição, os três primeiros itens são ``None`` e ``motivo`` descreve a causa.
    """
    if not isinstance(evento, dict):
        return None, None, None, "evento_nao_e_dicionario"

    ausentes = [c for c in CAMPOS_OBRIGATORIOS if c not in evento]
    if ausentes:
        return None, None, None, "campos_ausentes:" + ",".join(ausentes)

    vazios = [
        c
        for c in CAMPOS_OBRIGATORIOS
        if not isinstance(evento[c], str) or not evento[c].strip()
    ]
    if vazios:
        return None, None, None, "valores_nulos_ou_vazios:" + ",".join(vazios)

    try:
        inicio = _parse_iso(evento["inicio"])
    except ValueError:
        return None, None, None, "inicio_invalido"
    try:
        fim = _parse_iso(evento["fim"])
    except ValueError:
        return None, None, None, "fim_invalido"

    if fim <= inicio:
        return None, None, None, "fim_menor_ou_igual_inicio"

    normalizado = dict(evento)
    normalizado["recurso"] = evento["recurso"].strip().lower()
    return normalizado, inicio, fim, ""


def processar_lote_eventos(eventos: list[dict]) -> dict:
    """Valida eventos e detecta conflitos de horário por recurso.

    Regras:
        * Eventos sem as chaves ``id``, ``recurso``, ``inicio``, ``fim``, com
          valores nulos/vazios, datas ISO inválidas ou ``fim <= inicio`` são
          inválidos.
        * ``recurso`` é normalizado (minúsculas, sem espaços nas pontas).
        * Por recurso, eventos são ordenados por ``inicio`` (empates preservam a
          ordem original). Um evento que começa antes do fim do último evento
          aprovado é conflito e não participa de comparações futuras. Encostar
          (``inicio == fim`` anterior) não é conflito.

    Args:
        eventos: lista de dicionários de eventos.

    Returns:
        Dicionário com ``"aprovados"``, ``"conflitos"`` e ``"invalidos"``,
        cada lista na ordem original de entrada.
    """
    invalidos: list[dict[str, str | None]] = []
    validos: list[tuple[int, dict[str, Any], datetime, datetime]] = []

    for idx, evento in enumerate(eventos):
        normalizado, inicio, fim, motivo = _validar(evento)
        if normalizado is None or inicio is None or fim is None:
            id_ev = evento.get("id") if isinstance(evento, dict) else None
            invalidos.append({"id": id_ev if isinstance(id_ev, str) else None, "motivo": motivo})
            continue
        validos.append((idx, normalizado, inicio, fim))

    por_recurso: dict[str, list[tuple[int, dict[str, Any], datetime, datetime]]] = {}
    for item in validos:
        por_recurso.setdefault(item[1]["recurso"], []).append(item)

    aprovados_idx: list[tuple[int, dict[str, Any]]] = []
    conflitos_idx: list[tuple[int, str]] = []

    for itens in por_recurso.values():
        itens.sort(key=lambda t: (t[2], t[0]))
        fim_ativo: datetime | None = None
        for idx, ev, inicio, fim in itens:
            if fim_ativo is not None and inicio < fim_ativo:
                conflitos_idx.append((idx, ev["id"]))
            else:
                aprovados_idx.append((idx, ev))
                fim_ativo = fim

    aprovados_idx.sort(key=lambda t: t[0])
    conflitos_idx.sort(key=lambda t: t[0])

    return {
        "aprovados": [ev for _, ev in aprovados_idx],
        "conflitos": [
            {"id": id_ev, "motivo": "sobreposicao_horario"} for _, id_ev in conflitos_idx
        ],
        "invalidos": invalidos,
    }


if __name__ == "__main__":

    def ev(i: Any, r: Any, a: Any, b: Any) -> dict:
        return {"id": i, "recurso": r, "inicio": a, "fim": b}

    # 1. Lista vazia
    assert processar_lote_eventos([]) == {"aprovados": [], "conflitos": [], "invalidos": []}

    # 2. Evento válido + normalização de recurso
    r = processar_lote_eventos([ev("a", "  Sala-1 ", "2025-01-01T10:00", "2025-01-01T11:00")])
    assert r["aprovados"][0]["recurso"] == "sala-1" and not r["conflitos"] and not r["invalidos"]

    # 3. Encostar não é conflito
    r = processar_lote_eventos([
        ev("a", "s", "2025-01-01T10:00", "2025-01-01T11:00"),
        ev("b", "s", "2025-01-01T11:00", "2025-01-01T12:00"),
    ])
    assert [e["id"] for e in r["aprovados"]] == ["a", "b"] and not r["conflitos"]

    # 4. Sobreposição: o que começa depois é conflito
    r = processar_lote_eventos([
        ev("b", "s", "2025-01-01T10:30", "2025-01-01T11:30"),
        ev("a", "s", "2025-01-01T10:00", "2025-01-01T11:00"),
    ])
    assert [e["id"] for e in r["aprovados"]] == ["a"]
    assert r["conflitos"] == [{"id": "b", "motivo": "sobreposicao_horario"}]

    # 5. Conflito não fica ativo: c só colide com b (conflitante), então é aprovado
    r = processar_lote_eventos([
        ev("a", "s", "2025-01-01T10:00", "2025-01-01T11:00"),
        ev("b", "s", "2025-01-01T10:30", "2025-01-01T13:00"),
        ev("c", "s", "2025-01-01T11:00", "2025-01-01T12:00"),
    ])
    assert [e["id"] for e in r["aprovados"]] == ["a", "c"]
    assert [c["id"] for c in r["conflitos"]] == ["b"]

    # 6. Mesmo início: mantém o primeiro da lista original
    r = processar_lote_eventos([
        ev("x", "s", "2025-01-01T10:00", "2025-01-01T11:00"),
        ev("y", "s", "2025-01-01T10:00", "2025-01-01T10:30"),
    ])
    assert [e["id"] for e in r["aprovados"]] == ["x"]
    assert [c["id"] for c in r["conflitos"]] == ["y"]

    # 7. Recursos diferentes (e normalização) não conflitam entre si / conflitam se iguais
    r = processar_lote_eventos([
        ev("a", "Sala", "2025-01-01T10:00", "2025-01-01T11:00"),
        ev("b", "sala ", "2025-01-01T10:15", "2025-01-01T10:45"),
        ev("c", "lab", "2025-01-01T10:15", "2025-01-01T10:45"),
    ])
    assert [e["id"] for e in r["aprovados"]] == ["a", "c"]
    assert [c["id"] for c in r["conflitos"]] == ["b"]

    # 8. Inválidos
    r = processar_lote_eventos([
        {"id": "1", "recurso": "s", "inicio": "2025-01-01T10:00"},              # chave ausente
        ev("2", "s", None, "2025-01-01T11:00"),                                  # nulo
        ev("3", "   ", "2025-01-01T10:00", "2025-01-01T11:00"),                  # vazio
        ev("4", "s", "nao-e-data", "2025-01-01T11:00"),                          # inicio inválido
        ev("5", "s", "2025-01-01T10:00", "31/12/2025"),                          # fim inválido
        ev("6", "s", "2025-01-01T11:00", "2025-01-01T10:00"),                    # fim < inicio
        ev("7", "s", "2025-01-01T10:00", "2025-01-01T10:00"),                    # fim == inicio
        {"recurso": "s", "inicio": "2025-01-01T10:00", "fim": "2025-01-01T11:00"},  # sem id
        ev(9, "s", "2025-01-01T10:00", "2025-01-01T11:00"),                      # id não-str
        "não é dict",                                                            # tipo errado
    ])  # type: ignore[list-item]
    assert not r["aprovados"] and not r["conflitos"]
    assert [i["id"] for i in r["invalidos"]] == ["1", "2", "3", "4", "5", "6", "7", None, None, None]
    assert all(isinstance(i["motivo"], str) and i["motivo"] for i in r["invalidos"])

    # 9. Fuso horário: mesmo instante em offsets distintos e sufixo Z
    r = processar_lote_eventos([
        ev("a", "s", "2025-01-01T10:00:00Z", "2025-01-01T11:00:00Z"),
        ev("b", "s", "2025-01-01T07:30:00-03:00", "2025-01-01T08:30:00-03:00"),
    ])
    assert [c["id"] for c in r["conflitos"]] == ["b"]

    # 10. Estrutura do retorno
    assert set(r) == {"aprovados", "conflitos", "invalidos"}

    print("Todos os testes passaram.")
