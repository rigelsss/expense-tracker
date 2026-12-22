import json
from json.decoder import JSONDecodeError
import sys

ARQUIVO = 'despesas.json'

def carregar_despesas(arquivo=ARQUIVO):
    try:
        with open(arquivo, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except JSONDecodeError:    
        print(f"Erro: {arquivo} está corrompido.")
        sys.exit(1)
        


def salvar_despesas(despesas, arquivo=ARQUIVO):
    with open(arquivo, 'w', encoding='utf-8') as f:
        json.dump(despesas, f, ensure_ascii=False, indent=4)
