import logging

from flask import Blueprint, jsonify

from auth import exige_jwt
from services import produtos_service

logger = logging.getLogger(__name__)

bp_produtos = Blueprint("produtos", __name__)


@bp_produtos.get("/produtos")
@exige_jwt
def listar_produtos():
    """Lista os produtos da tabela produto."""
    try:
        produtos = produtos_service.listar_produtos()
    except Exception:
        logger.exception("Falha ao listar produtos")
        return jsonify({"dados": None, "erro": "erro ao listar produtos"}), 500
    return jsonify({"dados": produtos, "erro": None})
