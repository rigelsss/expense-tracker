import json
from json.decoder import JSONDecodeError
import sys
from datetime import datetime

ARQUIVO = 'despesas.json'
CAMPOS_OBRIGATORIOS = {'id': int, 'date': str, 'description': str, 'amount': (int, float)}


def encerrar_formato_invalido(arquivo) -> None:
    print(f"Erro: {arquivo} está com formato inválido.")
    sys.exit(1)


def carregar_despesas(arquivo=ARQUIVO):
    try:
        with open(arquivo, 'r', encoding='utf-8') as despesas_file:
            despesas = json.load(despesas_file)
    except FileNotFoundError:
        return []
    except JSONDecodeError:    
        print(f"Erro: {arquivo} está corrompido.")
        sys.exit(1)
    
    if not isinstance(despesas, list):
        encerrar_formato_invalido(arquivo)
        
    for despesa in despesas:
        if not isinstance(despesa, dict):
            encerrar_formato_invalido(arquivo)

        for campo, tipo in CAMPOS_OBRIGATORIOS.items():
            if campo not in despesa:
                encerrar_formato_invalido(arquivo)
            
            if not isinstance(despesa[campo], tipo):
                encerrar_formato_invalido(arquivo)
        
        try:
            datetime.strptime(despesa['date'], '%Y-%m-%d')
        except ValueError:
            encerrar_formato_invalido(arquivo)

    return despesas 


def salvar_despesas(despesas, arquivo=ARQUIVO):
    with open(arquivo, 'w', encoding='utf-8') as f:
        json.dump(despesas, f, ensure_ascii=False, indent=4)
