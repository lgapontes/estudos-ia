from flask import Blueprint, jsonify

from services.saude_service import verificar_saude

bp_saude = Blueprint("saude", __name__)


@bp_saude.get("/saude")
def obter_saude():
    """Informa se a API está no ar."""
    return jsonify({"dados": verificar_saude(), "erro": None})