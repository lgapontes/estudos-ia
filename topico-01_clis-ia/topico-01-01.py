from datetime import datetime, date
from typing import Union

def comparar_datas(data1: Union[str, date, datetime], data2: Union[str, date, datetime], formato: str = "%d/%m/%Y") -> str:
    """
    Compara duas datas e retorna se a primeira é maior, menor ou igual à segunda.
    Aceita strings (no formato especificado) ou objetos date/datetime.
    """
    def _normalizar(d: Union[str, date, datetime]) -> datetime:
        if isinstance(d, str):
            return datetime.strptime(d, formato)
        if isinstance(d, datetime):
            return d
        if isinstance(d, date):
            return datetime.combine(d, datetime.min.time())
        raise TypeError("Formato de data inválido. Use str, date ou datetime.")

    dt1 = _normalizar(data1)
    dt2 = _normalizar(data2)

    if dt1 > dt2:
        return "A primeira data é maior que a segunda."
    elif dt1 < dt2:
        return "A primeira data é menor que a segunda."
    else:
        return "A primeira data é igual à segunda."


# --- Testes ---
if __name__ == "__main__":
    # 1. Testando com strings no padrão brasileiro (DD/MM/AAAA)
    print("Teste 1 (Maior):", comparar_datas("15/12/2026", "10/12/2026"))
    print("Teste 2 (Menor):", comparar_datas("01/01/2026", "10/12/2026"))
    print("Teste 3 (Igual):", comparar_datas("10/12/2026", "10/12/2026"))

    # 2. Testando com objetos datetime e date
    d_ontem = date(2026, 12, 9)
    d_hoje = datetime(2026, 12, 10, 0, 0)
    print("Teste 4 (Objetos):", comparar_datas(d_ontem, d_hoje))

    # 3. Testando com data e hora completas (passando formato customizado)
    formato_completo = "%d/%m/%Y %H:%M:%S"
    print(
        "Teste 5 (Com horas):",
        comparar_datas("10/12/2026 14:30:00", "10/12/2026 09:15:00", formato=formato_completo)
    )
