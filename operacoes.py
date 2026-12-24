def reais_para_centavos(valor: float) -> int:
    return round(valor * 100)


def proximo_id(despesas: list) -> int:
    if not despesas:
        return 1
    
    max_id = max(despesa['id'] for despesa in despesas)
    return max_id + 1