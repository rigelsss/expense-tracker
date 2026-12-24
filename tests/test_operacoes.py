from operacoes import reais_para_centavos, proximo_id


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
    print(proximo_id(despesas))
    assert proximo_id(despesas) == 6