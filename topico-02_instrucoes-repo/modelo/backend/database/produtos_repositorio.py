from database.conexao import obter_conexao


def listar_produtos() -> list[dict]:
    """Retorna todos os registros da tabela produto."""
    conexao = obter_conexao()
    try:
        cursor = conexao.cursor(dictionary=True)
        cursor.execute("SELECT * FROM produto")
        return cursor.fetchall()
    finally:
        conexao.close()
