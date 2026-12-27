from armazenamento import ARQUIVO, carregar_despesas, salvar_despesas
from datetime import date
import sys
import math


def reais_para_centavos(valor: float) -> int:
    return round(valor * 100)


def centavos_para_reais(valor: int) -> str:
    reais = valor // 100
    centavos = valor % 100
    return f"R$ {reais},{centavos:02d}"


def formatar_data(data: str) -> str:
    ano, mes, dia = data.split('-')
    return f"{dia}/{mes}/{ano}"


def encurtar_descricao(descricao: str) -> str:
    if len(descricao) > 20:
        return descricao[:17] + "..."
    return descricao


def formatar_linha(despesa: dict) -> str:
    id_despesa = despesa['id']
    data_formatada = formatar_data(despesa['date'])
    descricao = encurtar_descricao(despesa['description'])
    valor_formatado = centavos_para_reais(despesa['amount'])
    
    return f"{id_despesa:<5}{data_formatada:<13}{descricao:<20}{valor_formatado:>13}"


def montar_tabela(despesas: list) -> list:
    tabela = ["ID   Data         Descrição                   Valor"]
    
    for despesa in despesas:
        linha = formatar_linha(despesa)
        tabela.append(linha)
    
    return tabela

def proximo_id(despesas: list) -> int:
    if not despesas:
        return 1
    
    max_id = max(despesa['id'] for despesa in despesas)
    return max_id + 1


def buscar_despesa(despesas: list, id_despesa: int) -> dict:
    for despesa in despesas:
        if despesa['id'] == id_despesa:
            return despesa
    
    print(f"Erro: despesa {id_despesa} não encontrada.")
    sys.exit(1)
    

def validar_valor(valor: float) -> None:
    if not math.isfinite(valor):
        print("Erro: o valor precisa ser um número válido.")
        sys.exit(1)
        
    centavos = reais_para_centavos(valor)
    if centavos <= 0:
        print("Erro: o valor precisa ser maior que zero.")
        sys.exit(1)
        

def validar_descricao(descricao: str) -> str:
    descricao = descricao.strip()
    
    if not descricao:
        print("Erro: a descrição não pode ficar vazia.")
        sys.exit(1)
    
    return descricao

def adicionar(descricao: str, valor: float, arquivo=ARQUIVO) -> int:

    validar_valor(valor)
        
    descricao = validar_descricao(descricao)

    despesas = carregar_despesas(arquivo)
    
    despesa = {
        "id": proximo_id(despesas),
        "date": date.today().isoformat(),
        "description": descricao,
        "amount": reais_para_centavos(valor)
    }
    
    despesas.append(despesa)
    salvar_despesas(despesas, arquivo)
    
    return despesa['id']


def remover(id_despesa: int, arquivo=ARQUIVO):
    despesas = carregar_despesas(arquivo)
    
    despesa = buscar_despesa(despesas, id_despesa)
    despesas.remove(despesa)
    salvar_despesas(despesas, arquivo)
    

def atualizar(id_despesa: int, descricao=None, valor=None, arquivo=ARQUIVO) -> None:
    despesas = carregar_despesas(arquivo)
    despesa = buscar_despesa(despesas, id_despesa)
        
    if descricao is not None:
        descricao = validar_descricao(descricao)
        
        despesa['description'] = descricao

    
    if valor is not None:
        validar_valor(valor)
        
        despesa['amount'] = reais_para_centavos(valor)

    salvar_despesas(despesas, arquivo)
        

def calcular_total(despesas: list) -> int:
    total = 0
    
    for despesa in despesas:
        total += despesa['amount']
    
    return total


def filtrar_por_mes(despesas: list, mes: int, ano: int) -> list:
    despesas_filtradas = []
    
    for despesa in despesas:
        data = despesa['date']
        ano_despesa, mes_despesa, _ = map(int, data.split('-'))
        
        if ano_despesa == ano and mes_despesa == mes:
            despesas_filtradas.append(despesa)
    
    return despesas_filtradas