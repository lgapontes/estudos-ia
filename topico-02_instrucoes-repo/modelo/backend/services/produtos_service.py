from database import produtos_repositorio


def listar_produtos() -> list[dict]:
    """Lista os produtos cadastrados."""
    return produtos_repositorio.listar_produtos()
