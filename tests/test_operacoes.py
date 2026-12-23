from operacoes import reais_para_centavos


def test_reais_para_centavos():
    assert reais_para_centavos(20) == 2000
    assert reais_para_centavos(10.50) == 1050
    assert reais_para_centavos(19.99) == 1999  