import os
from functools import wraps

import jwt
from flask import jsonify, request


def exige_jwt(funcao):
    """Bloqueia a rota se o cabeçalho Authorization não tiver um JWT válido."""
    @wraps(funcao)
    def verificar(*args, **kwargs):
        cabecalho = request.headers.get("Authorization", "")
        if not cabecalho.startswith("Bearer "):
            return jsonify({"dados": None, "erro": "token ausente"}), 401
        try:
            jwt.decode(cabecalho[7:], os.environ["JWT_SEGREDO"], algorithms=["HS256"])
        except jwt.PyJWTError:
            return jsonify({"dados": None, "erro": "token inválido"}), 401
        return funcao(*args, **kwargs)
    return verificar