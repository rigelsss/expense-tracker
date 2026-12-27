import pytest

from armazenamento import carregar_despesas, salvar_despesas


def test_despesa_sem_campo_obrigatorio_encerrar_com_codigo_1(tmp_path):
    arquivo_teste = tmp_path / "despesas_incompleta.json"
    despesa_incompleta = [{
        "id": 1,
        "date": "2026-12-23",
        "description": "Almoço"
    }]
    
    salvar_despesas(despesa_incompleta, arquivo_teste)
    
    with pytest.raises(SystemExit) as e:
        carregar_despesas(arquivo_teste)
        
    assert e.value.code == 1

def test_json_que_nao_e_lista_encerra_com_codigo_1(tmp_path):
    arquivo_teste = tmp_path / "despesas_nao_lista.json"
    despesas_nao_lista = {"id": 1}
    salvar_despesas(despesas_nao_lista, arquivo_teste)

    with pytest.raises(SystemExit) as e:
        carregar_despesas(arquivo_teste)

    assert e.value.code == 1
        
    
def test_arquivo_inexistente_devolve_lista_vazia():
    resultado = carregar_despesas('arquivo_inexistente.json')
    assert resultado == []
    

def test_salvar_e_carregar_devolve_as_mesmas_despesas(tmp_path):
    
    arquivo_teste = tmp_path / "despesas_teste.json"
    despesas = [
        {
            "id": 1,
            "date": "2026-12-23", 
            "description": "Almoço",
            "amount": 2000
        }
    ]
    salvar_despesas(despesas, arquivo_teste)
    resultado = carregar_despesas(arquivo_teste)
    assert resultado == despesas


def test_arquivo_corrompido_encerra_com_codigo_1(tmp_path):
    arquivo_teste = tmp_path / "despesas_corrompido.json"
    arquivo_teste.write_text("{corrompido: true", encoding='utf-8')  # JSON inválido
    
    with pytest.raises(SystemExit) as e:
        carregar_despesas(arquivo_teste)
        
    assert e.value.code == 1
    
    
def test_item_que_nao_e_dicionario_encerra_com_codigo_1(tmp_path):
    arquivo_teste = tmp_path / "despesas_item_invalido.json"
    despesas_invalidas = [5]
    
    salvar_despesas(despesas_invalidas, arquivo_teste)
    
    with pytest.raises(SystemExit) as e:
        carregar_despesas(arquivo_teste)
    
    assert e.value.code == 1
    
    
def test_campo_com_tipo_errado_encerra_com_codigo_1(tmp_path):
    arquivo_teste = tmp_path / "despesas_tipo_errado.json"
    despesa_tipo_errado = [{
        "id": 1,
        "date": "2026-12-23",
        "description": "Almoço",
        "amount": "abc"
    }]
    
    salvar_despesas(despesa_tipo_errado, arquivo_teste)
    
    with pytest.raises(SystemExit) as e:
        carregar_despesas(arquivo_teste)
        
    assert e.value.code == 1
    
def test_data_fora_do_formato_encerra_com_codigo_1(tmp_path):
    arquivo_teste = tmp_path / "despesas_data_invalida.json"
    
    despesa_data_invalida = [{
        "id": 1,
        "date": "ontem",
        "description": "Almoço",
        "amount": 2000
    }]
    
    salvar_despesas(despesa_data_invalida, arquivo_teste)
    
    with pytest.raises(SystemExit) as e:
        carregar_despesas(arquivo_teste)
        
    assert e.value.code == 1