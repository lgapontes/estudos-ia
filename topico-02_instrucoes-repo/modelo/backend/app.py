from flask import Flask

from routes.produtos import bp_produtos
from routes.saude import bp_saude


def create_app() -> Flask:
    app = Flask(__name__)
    app.register_blueprint(bp_saude, url_prefix="/api/v1")
    app.register_blueprint(bp_produtos, url_prefix="/api/v1")
    return app


app = create_app()