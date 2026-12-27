from operacoes import reais_para_centavos, proximo_id
from armazenamento import carregar_despesas
from operacoes import adicionar, buscar_despesa, remover, atualizar
from datetime import date
import pytest
from operacoes import centavos_para_reais, formatar_data, formatar_linha, montar_tabela, calcular_total, filtrar_por_mes, encurtar_descricao, validar_valor

hoje = date.today().isoformat()

def test_reais_para_centavos():
    assert reais_para_centavos(20) == 2000
    assert reais_para_centavos(10.50) == 1050
    assert reais_para_centavos(19.99) == 1999  
    
def test_proximo_id_lista_vazia():
    assert proximo_id([]) == 1
    

def test_proximo_id_usa_o_maior_id():
    despesas = [
        {"id": 1},
        {"id": 5},
        {"id": 3}
    ]
    assert proximo_id(despesas) == 6
    

def test_adicionar_salva_a_despesa(tmp_path):
    arquivo_teste = tmp_path / "despesas.json"
    assert 1 == adicionar("Almoço", 20, arquivo=arquivo_teste)
    assert 2 == adicionar("Jantar", 10.50, arquivo=arquivo_teste)

    despesas_salvas = carregar_despesas(arquivo=arquivo_teste)
    
    assert despesas_salvas[1]['id'] == 2
    assert despesas_salvas[1]['description'] == "Jantar"
    assert despesas_salvas[1]['amount'] == 1050
    assert despesas_salvas[1]['date'] == hoje
    assert len(despesas_salvas) == 2
    

def test_adicionar_valor_zero_encerra_com_codigo_1(tmp_path):
    arquivo_teste = tmp_path / "despesas.json"
    
    with pytest.raises(SystemExit) as e:
        adicionar("Almoço", 0, arquivo=arquivo_teste)
    assert e.value.code == 1
    
    
def test_adicionar_valor_negativo_encerra_com_codigo_1(tmp_path):
    arquivo_teste = tmp_path / "despesas.json"
    
    with pytest.raises(SystemExit) as e:
        adicionar("Almoço", -5, arquivo=arquivo_teste)
    assert e.value.code == 1
    

def test_adicionar_descricao_vazia_encerra_com_codigo_1(tmp_path):
    arquivo_teste = tmp_path / "despesas.json"
    
    with pytest.raises(SystemExit) as e:
        adicionar("", 20, arquivo=arquivo_teste)
    assert e.value.code == 1
    

def test_adicionar_descricao_so_com_espacos_encerra_com_codigo_1(tmp_path):
    arquivo_teste = tmp_path / "despesas.json"
    
    with pytest.raises(SystemExit) as e:
        adicionar("   ", 20, arquivo=arquivo_teste)
    assert e.value.code == 1
    
    
def test_centavos_para_reais():
    assert centavos_para_reais(2000) == "R$ 20,00"
    assert centavos_para_reais(1050) == "R$ 10,50"
    assert centavos_para_reais(5) == "R$ 0,05"
    

def test_formatar_data():
    data_1_formatada = formatar_data("2026-12-26")
    data_2_formatada = formatar_data("2026-01-05")
    assert data_1_formatada == "26/12/2026"
    assert data_2_formatada == "05/01/2026"
    
    
def test_formatar_linha():
    
    despesa = {
        "id": 1,
        "date": "2026-12-22",
        "description": "Almoço",
        "amount": 2000
    }
    
    assert formatar_linha(despesa) == "1    22/12/2026   Almoço                   R$ 20,00"


def test_montar_tabela():
    despesas = [
        {
            "id": 1,
            "date": "2026-12-22",
            "description": "Almoço",
            "amount": 2000
        },
        {
            "id": 2,
            "date": "2026-12-23",
            "description": "Jantar",
            "amount": 1050
        }
    ]
    
    tabela = montar_tabela(despesas)
    
    assert len(tabela) == 3
    assert tabela[0] == "ID   Data         Descrição                   Valor"
    assert tabela[1] == "1    22/12/2026   Almoço                   R$ 20,00"
    assert tabela[2] == "2    23/12/2026   Jantar                   R$ 10,50"
    
    

def test_buscar_despesa_devolve_a_despesa_do_id():
    despesas = [
        {
            "id": 1,
            "date": "2026-12-22",
            "description": "Almoço",
            "amount": 2000
        },
        {
            "id": 2,
            "date": "2026-12-23",
            "description": "Jantar",
            "amount": 1050
        }
    ]
    
    despesa = buscar_despesa(despesas, 2)
    assert despesa['id'] == 2
    
    

def test_buscar_despesa_inexistente_encerra_com_codigo_1():
    despesas = [
        {
            "id": 1,
            "date": "2026-12-22",
            "description": "Almoço",
            "amount": 2000
        },
        {
            "id": 2,
            "date": "2026-12-23",
            "description": "Jantar",
            "amount": 1050
        }
    ]
    with pytest.raises(SystemExit) as e:
        despesa_inexistente_id = buscar_despesa(despesas, 7)
    assert e.value.code == 1
    
    
def test_remover_apaga_a_despesa(tmp_path):
    arquivo_teste = tmp_path / "despesas.json"
    
    adicionar("Almoço", 20, arquivo=arquivo_teste)
    adicionar("Jantar", 10.50, arquivo=arquivo_teste)
    remover(1, arquivo=arquivo_teste)
    
    despesas_salvas = carregar_despesas(arquivo=arquivo_teste)
    assert len(despesas_salvas) == 1
    assert despesas_salvas[0]['id'] == 2
    
    
def test_atualizar_so_o_valor_mantem_a_descricao(tmp_path):
    arquivo_teste = tmp_path / "despesas.json"
    
    adicionar("Almoço", 20, arquivo=arquivo_teste)
    atualizar(1, valor=25, arquivo=arquivo_teste)
    
    despesas_salvas = carregar_despesas(arquivo=arquivo_teste)
    assert despesas_salvas[0]['description'] == "Almoço"
    assert despesas_salvas[0]['amount'] == 2500
    
    
def test_atualizar_so_a_descricao_mantem_o_valor(tmp_path):
    arquivo_teste = tmp_path / "despesas.json"
    
    adicionar("Almoço", 20, arquivo=arquivo_teste)
    atualizar(1, descricao="Mercado", arquivo=arquivo_teste)
    
    despesas_salvas = carregar_despesas(arquivo=arquivo_teste)
    assert despesas_salvas[0]['description'] == "Mercado"
    assert despesas_salvas[0]['amount'] == 2000
    
    
def test_atualizar_valor_zero_encerra_com_codigo_1(tmp_path):
    arquivo_teste = tmp_path / "despesas.json"
    
    adicionar("Almoço", 20, arquivo=arquivo_teste)
    
    with pytest.raises(SystemExit) as e:
        atualizar(1, valor=0, arquivo=arquivo_teste)
    assert e.value.code == 1
    
    
def test_atualizar_descricao_vazia_encerra_com_codigo_1(tmp_path):
    arquivo_teste = tmp_path / "despesas.json"
    
    adicionar("Almoço", 20, arquivo=arquivo_teste)
       
    with pytest.raises(SystemExit) as e:
        atualizar(1, descricao="     ", arquivo=arquivo_teste)
    assert e.value.code == 1
    
    
def test_calcular_total_soma_os_valores():
    despesas = [
        {
            "amount": 2000
        },
        {
            "amount": 1050
        }
    ]
    
    total = calcular_total(despesas)
    assert total == 3050
    
    
def test_calcular_total_lista_vazia():
    despesas = []
    
    total = calcular_total(despesas)
    assert total == 0
    

def test_filtrar_por_mes():
    despesas = [
        {
            "id": 1,
            "date": "2026-12-22"
        },
        {
            "id": 2,
            "date": "2026-11-10"
        },
        {
            "id": 3,
            "date": "2025-12-05"
        }
    ]
    
    despesas_por_mes = filtrar_por_mes(despesas, 12, 2026)
    assert len(despesas_por_mes) == 1
    assert despesas_por_mes[0]['id'] == 1
    
    
def test_atualizar_valor_menor_que_um_centavo_encerra_com_codigo_1(tmp_path):
    arquivo_teste = tmp_path / "despesas.json"
    
    adicionar("Almoço", 20, arquivo=arquivo_teste)
    
    with pytest.raises(SystemExit) as e:
        atualizar(1, valor=0.001, arquivo=arquivo_teste)
    assert e.value.code == 1
    
def test_encurtar_descricao():
    assert encurtar_descricao("Almoço") == "Almoço"
    assert encurtar_descricao("12345678901234567890") == "12345678901234567890"
    assert encurtar_descricao("Presente de aniversário da minha mãe") == "Presente de anive..."
    
    
def test_validar_valor_nan_encerra_com_codigo_1():
    
    with pytest.raises(SystemExit) as e:
        validar_valor(float('nan'))
    
    assert e.value.code == 1