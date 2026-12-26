import json
from json.decoder import JSONDecodeError
import sys

ARQUIVO = 'despesas.json'
CAMPOS_OBRIGATORIOS = ['id', 'date', 'description', 'amount']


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
        print(f"Erro: {arquivo} está com formato inválido.")
        sys.exit(1)
        
    for despesa in despesas:
        if not isinstance(despesa, dict):
            print(f"Erro: {arquivo} está com formato inválido.")
            sys.exit(1)

        for campo in CAMPOS_OBRIGATORIOS:
            if campo not in despesa:
                print(f"Erro: {arquivo} está com formato inválido.")
                sys.exit(1)
                
    return despesas 


def salvar_despesas(despesas, arquivo=ARQUIVO):
    with open(arquivo, 'w', encoding='utf-8') as f:
        json.dump(despesas, f, ensure_ascii=False, indent=4)
