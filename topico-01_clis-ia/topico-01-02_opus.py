"""Processamento de lotes de eventos com validação e detecção de conflitos.

Usa apenas a biblioteca padrão do Python (3.11+).
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, TypedDict

CAMPOS_OBRIGATORIOS: tuple[str, ...] = ("id", "recurso", "inicio", "fim")

MOTIVO_NAO_DICIONARIO = "evento_nao_e_dicionario"
MOTIVO_CAMPOS_AUSENTES = "campos_obrigatorios_ausentes"
MOTIVO_CAMPOS_VAZIOS = "campos_nulos_ou_vazios"
MOTIVO_TIPO_INVALIDO = "tipo_invalido"
MOTIVO_DATA_INVALIDA = "data_iso_invalida"
MOTIVO_INTERVALO_INVALIDO = "fim_menor_ou_igual_inicio"
MOTIVO_SOBREPOSICAO = "sobreposicao_horario"


class Rejeicao(TypedDict):
    """Registro de evento rejeitado (inválido ou em conflito)."""

    id: str | None
    motivo: str


class ResultadoLote(TypedDict):
    """Estrutura de retorno de :func:`processar_lote_eventos`."""

    aprovados: list[dict[str, Any]]
    conflitos: list[Rejeicao]
    invalidos: list[Rejeicao]


def _extrair_id(evento: Any) -> str | None:
    """Retorna o ``id`` do evento se for uma string não vazia; caso contrário ``None``."""
    if isinstance(evento, dict):
        valor = evento.get("id")
        if isinstance(valor, str) and valor.strip():
            return valor
    return None


def _parse_iso(valor: str) -> datetime | None:
    """Converte uma string ISO 8601 em ``datetime`` comparável.

    Datas sem fuso horário (naive) são interpretadas como UTC, para que possam
    ser comparadas com datas que possuem fuso. Retorna ``None`` se inválida.
    """
    try:
        data = datetime.fromisoformat(valor.strip())
    except ValueError:
        return None
    if data.tzinfo is None:
        data = data.replace(tzinfo=timezone.utc)
    return data


def _validar_evento(
    evento: Any,
) -> tuple[dict[str, Any], datetime, datetime] | Rejeicao:
    """Valida um evento.

    Retorna ``(evento_normalizado, inicio, fim)`` quando válido, ou um
    dicionário de rejeição ``{"id", "motivo"}`` quando inválido.
    """
    id_evento = _extrair_id(evento)

    if not isinstance(evento, dict):
        return {"id": None, "motivo": MOTIVO_NAO_DICIONARIO}

    if any(campo not in evento for campo in CAMPOS_OBRIGATORIOS):
        return {"id": id_evento, "motivo": MOTIVO_CAMPOS_AUSENTES}

    for campo in CAMPOS_OBRIGATORIOS:
        valor = evento[campo]
        if valor is None or (isinstance(valor, str) and not valor.strip()):
            return {"id": id_evento, "motivo": MOTIVO_CAMPOS_VAZIOS}
        if not isinstance(valor, str):
            return {"id": id_evento, "motivo": MOTIVO_TIPO_INVALIDO}

    inicio = _parse_iso(evento["inicio"])
    fim = _parse_iso(evento["fim"])
    if inicio is None or fim is None:
        return {"id": id_evento, "motivo": MOTIVO_DATA_INVALIDA}

    if fim <= inicio:
        return {"id": id_evento, "motivo": MOTIVO_INTERVALO_INVALIDO}

    normalizado = dict(evento)
    normalizado["recurso"] = evento["recurso"].strip().lower()
    return normalizado, inicio, fim


def processar_lote_eventos(eventos: list[dict]) -> dict:
    """Valida um lote de eventos e detecta conflitos de horário por recurso.

    Regras:
        * Eventos sem as chaves ``id``, ``recurso``, ``inicio`` e ``fim``, com
          valores nulos/vazios, com datas ISO 8601 inválidas ou com
          ``fim <= inicio`` são descartados como inválidos.
        * ``recurso`` é normalizado (``strip`` + minúsculas).
        * Por recurso, os eventos são ordenados por ``inicio`` (empate resolvido
          pela ordem original). Um evento que começa antes do término do último
          evento aprovado é marcado como conflito e não participa das
          comparações seguintes. Encostar (``inicio == fim`` anterior) não é
          conflito.

    A entrada não é modificada. As três listas de saída preservam a ordem
    original dos eventos na entrada.

    Args:
        eventos: Lista de dicionários representando eventos.

    Returns:
        Dicionário com as chaves ``"aprovados"``, ``"conflitos"`` e
        ``"invalidos"``.
    """
    invalidos: list[tuple[int, Rejeicao]] = []
    # recurso -> lista de (indice_original, inicio, fim, evento_normalizado)
    por_recurso: dict[str, list[tuple[int, datetime, datetime, dict[str, Any]]]] = {}

    for indice, evento in enumerate(eventos):
        resultado = _validar_evento(evento)
        if isinstance(resultado, tuple):
            normalizado, inicio, fim = resultado
            por_recurso.setdefault(normalizado["recurso"], []).append(
                (indice, inicio, fim, normalizado)
            )
        else:
            invalidos.append((indice, resultado))

    aprovados: list[tuple[int, dict[str, Any]]] = []
    conflitos: list[tuple[int, Rejeicao]] = []

    for lista in por_recurso.values():
        lista.sort(key=lambda item: (item[1], item[0]))
        fim_ativo: datetime | None = None
        for indice, inicio, fim, normalizado in lista:
            if fim_ativo is not None and inicio < fim_ativo:
                conflitos.append(
                    (indice, {"id": normalizado["id"], "motivo": MOTIVO_SOBREPOSICAO})
                )
                continue
            aprovados.append((indice, normalizado))
            fim_ativo = fim

    resultado_final: ResultadoLote = {
        "aprovados": [ev for _, ev in sorted(aprovados, key=lambda x: x[0])],
        "conflitos": [c for _, c in sorted(conflitos, key=lambda x: x[0])],
        "invalidos": [i for _, i in sorted(invalidos, key=lambda x: x[0])],
    }
    return dict(resultado_final)


if __name__ == "__main__":

    def ids(itens: list[dict[str, Any]]) -> list[str | None]:
        """Extrai a lista de ids de uma lista de dicionários."""
        return [item["id"] for item in itens]

    contador: list[int] = [0]

    def caso(nome: str, condicao: bool) -> None:
        """Valida um cenário de teste e imprime o resultado."""
        assert condicao, f"FALHOU: {nome}"
        contador[0] += 1
        print(f"[ok] {nome}")

    # 1. Lote vazio
    r = processar_lote_eventos([])
    caso("lote vazio", r == {"aprovados": [], "conflitos": [], "invalidos": []})

    # 2. Evento válido simples + normalização de recurso + não mutação da entrada
    original = {"id": "a", "recurso": "  Sala A ", "inicio": "2024-01-01T10:00:00", "fim": "2024-01-01T11:00:00"}
    r = processar_lote_eventos([original])
    caso("evento válido aprovado", ids(r["aprovados"]) == ["a"])
    caso("recurso normalizado", r["aprovados"][0]["recurso"] == "sala a")
    caso("entrada não mutada", original["recurso"] == "  Sala A ")
    caso("retorno com exatamente 3 chaves", set(r) == {"aprovados", "conflitos", "invalidos"})

    # 3. Inválidos
    r = processar_lote_eventos([
        {"id": "sem_fim", "recurso": "x", "inicio": "2024-01-01T10:00"},
        {"recurso": "x", "inicio": "2024-01-01T10:00", "fim": "2024-01-01T11:00"},
        {"id": "nulo", "recurso": None, "inicio": "2024-01-01T10:00", "fim": "2024-01-01T11:00"},
        {"id": "vazio", "recurso": "   ", "inicio": "2024-01-01T10:00", "fim": "2024-01-01T11:00"},
        {"id": "", "recurso": "x", "inicio": "2024-01-01T10:00", "fim": "2024-01-01T11:00"},
        {"id": "data_ruim", "recurso": "x", "inicio": "2024-13-01T10:00", "fim": "2024-01-01T11:00"},
        {"id": "texto", "recurso": "x", "inicio": "amanhã", "fim": "2024-01-01T11:00"},
        {"id": "igual", "recurso": "x", "inicio": "2024-01-01T10:00", "fim": "2024-01-01T10:00"},
        {"id": "invertido", "recurso": "x", "inicio": "2024-01-01T11:00", "fim": "2024-01-01T10:00"},
        {"id": "tipo", "recurso": 123, "inicio": "2024-01-01T10:00", "fim": "2024-01-01T11:00"},
        "nao_sou_dict",  # type: ignore[list-item]
    ])
    caso("nenhum aprovado entre inválidos", r["aprovados"] == [] and r["conflitos"] == [])
    caso("inválidos com motivos corretos", r["invalidos"] == [
        {"id": "sem_fim", "motivo": MOTIVO_CAMPOS_AUSENTES},
        {"id": None, "motivo": MOTIVO_CAMPOS_AUSENTES},
        {"id": "nulo", "motivo": MOTIVO_CAMPOS_VAZIOS},
        {"id": "vazio", "motivo": MOTIVO_CAMPOS_VAZIOS},
        {"id": None, "motivo": MOTIVO_CAMPOS_VAZIOS},
        {"id": "data_ruim", "motivo": MOTIVO_DATA_INVALIDA},
        {"id": "texto", "motivo": MOTIVO_DATA_INVALIDA},
        {"id": "igual", "motivo": MOTIVO_INTERVALO_INVALIDO},
        {"id": "invertido", "motivo": MOTIVO_INTERVALO_INVALIDO},
        {"id": "tipo", "motivo": MOTIVO_TIPO_INVALIDO},
        {"id": None, "motivo": MOTIVO_NAO_DICIONARIO},
    ])

    # 4. Eventos encostados não conflitam
    r = processar_lote_eventos([
        {"id": "1", "recurso": "sala", "inicio": "2024-01-01T10:00", "fim": "2024-01-01T11:00"},
        {"id": "2", "recurso": "sala", "inicio": "2024-01-01T11:00", "fim": "2024-01-01T12:00"},
    ])
    caso("encostar não é conflito", ids(r["aprovados"]) == ["1", "2"] and r["conflitos"] == [])

    # 5. Sobreposição simples, com entrada fora de ordem
    r = processar_lote_eventos([
        {"id": "depois", "recurso": "sala", "inicio": "2024-01-01T10:30", "fim": "2024-01-01T12:00"},
        {"id": "antes", "recurso": "sala", "inicio": "2024-01-01T10:00", "fim": "2024-01-01T11:00"},
    ])
    caso("sobreposição marca o que começa depois", ids(r["aprovados"]) == ["antes"]
         and r["conflitos"] == [{"id": "depois", "motivo": MOTIVO_SOBREPOSICAO}])

    # 6. Mesmo início: mantém o primeiro da lista original
    r = processar_lote_eventos([
        {"id": "primeiro", "recurso": "sala", "inicio": "2024-01-01T10:00", "fim": "2024-01-01T10:30"},
        {"id": "segundo", "recurso": "sala", "inicio": "2024-01-01T10:00", "fim": "2024-01-01T12:00"},
    ])
    caso("empate de início mantém o primeiro", ids(r["aprovados"]) == ["primeiro"]
         and ids(r["conflitos"]) == ["segundo"])

    # 7. Evento em conflito não fica ativo para comparações futuras
    r = processar_lote_eventos([
        {"id": "A", "recurso": "sala", "inicio": "2024-01-01T10:00", "fim": "2024-01-01T11:00"},
        {"id": "B", "recurso": "sala", "inicio": "2024-01-01T10:30", "fim": "2024-01-01T13:00"},
        {"id": "C", "recurso": "sala", "inicio": "2024-01-01T11:30", "fim": "2024-01-01T12:00"},
    ])
    caso("conflito não bloqueia subsequentes", ids(r["aprovados"]) == ["A", "C"]
         and ids(r["conflitos"]) == ["B"])

    # 8. Evento longo aprovado bloqueia vários subsequentes
    r = processar_lote_eventos([
        {"id": "longo", "recurso": "sala", "inicio": "2024-01-01T08:00", "fim": "2024-01-01T18:00"},
        {"id": "x1", "recurso": "sala", "inicio": "2024-01-01T09:00", "fim": "2024-01-01T10:00"},
        {"id": "x2", "recurso": "sala", "inicio": "2024-01-01T12:00", "fim": "2024-01-01T13:00"},
        {"id": "ok", "recurso": "sala", "inicio": "2024-01-01T18:00", "fim": "2024-01-01T19:00"},
    ])
    caso("evento longo bloqueia contidos", ids(r["aprovados"]) == ["longo", "ok"]
         and ids(r["conflitos"]) == ["x1", "x2"])

    # 9. Recursos diferentes não conflitam; normalização agrupa variações
    r = processar_lote_eventos([
        {"id": "s1", "recurso": "Sala 1", "inicio": "2024-01-01T10:00", "fim": "2024-01-01T11:00"},
        {"id": "s2", "recurso": "sala 2", "inicio": "2024-01-01T10:00", "fim": "2024-01-01T11:00"},
        {"id": "s1b", "recurso": "  SALA 1", "inicio": "2024-01-01T10:15", "fim": "2024-01-01T10:45"},
    ])
    caso("agrupamento por recurso normalizado", ids(r["aprovados"]) == ["s1", "s2"]
         and ids(r["conflitos"]) == ["s1b"])

    # 10. Fusos horários: 10:00-03:00 == 13:00Z; sufixo Z aceito
    r = processar_lote_eventos([
        {"id": "br", "recurso": "sala", "inicio": "2024-01-01T10:00:00-03:00", "fim": "2024-01-01T11:00:00-03:00"},
        {"id": "utc", "recurso": "sala", "inicio": "2024-01-01T13:30:00Z", "fim": "2024-01-01T14:00:00Z"},
        {"id": "utc_ok", "recurso": "sala", "inicio": "2024-01-01T14:00:00+00:00", "fim": "2024-01-01T15:00:00+00:00"},
    ])
    caso("comparação com fusos distintos", ids(r["aprovados"]) == ["br", "utc_ok"]
         and ids(r["conflitos"]) == ["utc"])

    # 11. Sobreposição de 1 segundo é conflito
    r = processar_lote_eventos([
        {"id": "p", "recurso": "sala", "inicio": "2024-01-01T10:00:00", "fim": "2024-01-01T11:00:00"},
        {"id": "q", "recurso": "sala", "inicio": "2024-01-01T10:59:59", "fim": "2024-01-01T12:00:00"},
    ])
    caso("sobreposição de 1 segundo é conflito", ids(r["conflitos"]) == ["q"])

    # 12. Lote misto
    r = processar_lote_eventos([
        {"id": "v1", "recurso": "Auditório", "inicio": "2024-05-01T09:00", "fim": "2024-05-01T10:00"},
        {"id": "inv", "recurso": "Auditório", "inicio": "2024-05-01T09:00", "fim": "invalida"},
        {"id": "c1", "recurso": "auditório ", "inicio": "2024-05-01T09:59", "fim": "2024-05-01T10:30"},
        {"id": "v2", "recurso": "AUDITÓRIO", "inicio": "2024-05-01T10:00", "fim": "2024-05-01T10:30"},
    ])
    caso("lote misto", ids(r["aprovados"]) == ["v1", "v2"]
         and ids(r["conflitos"]) == ["c1"]
         and r["invalidos"] == [{"id": "inv", "motivo": MOTIVO_DATA_INVALIDA}])

    print(f"\nTodos os {contador[0]} casos de teste passaram.")
