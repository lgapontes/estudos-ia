import os

import mysql.connector


def obter_conexao():
    """Abre uma conexão com o MySQL usando as variáveis de ambiente DB_*."""
    return mysql.connector.connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ.get("DB_PORTA", "3306")),
        user=os.environ["DB_USUARIO"],
        password=os.environ["DB_SENHA"],
        database=os.environ["DB_NOME"],
    )
