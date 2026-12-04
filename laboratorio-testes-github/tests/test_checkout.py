import pytest
from src.checkout import calcular_valor_final


def test_compra_simples_sem_desconto_com_frete():
    assert calcular_valor_final(100.0) == 120.00


def test_compra_com_cupom_valido_e_frete():
    assert calcular_valor_final(100.0, cupom="VERAO10") == 110.00


def test_frete_gratis_por_valor_compra():
    assert calcular_valor_final(250.0) == 250.00


def test_cliente_vip_com_frete_gratis():
    assert calcular_valor_final(50.0, e_vip=True) == 50.00


def test_erro_cupom_expirado():
    with pytest.raises(ValueError, match="O cupom informado esta expirado."):
        calcular_valor_final(100.0, cupom="INVERNO20")


def test_erro_valor_compra_invalido():
    with pytest.raises(ValueError, match="O valor da compra deve ser maior que zero."):
        calcular_valor_final(0.0)


def test_cupom_invalido_levanta_value_error():
    with pytest.raises(ValueError, match="Cupom invalido."):
        calcular_valor_final(100.0, "CUPOM_QUE_NAO_EXISTE", False)


# Análise de valor limite e combinações.
@pytest.mark.parametrize("valor, cupom, vip, esperado", [
    (200.0, None, False, 200.00),
    (200.01, None, False, 200.01),
    (222.23, "VERAO10", False, 200.01),
    (100.0, "verao10", True, 90.00),
    (199.99, None, False, 219.99),
    (100.0, "FESTA20", False, 100.00),
    (250.0, "FESTA20", False, 200.00),
    (200.0, "VERAO10", False, 200.00),
    (100.0, " festa20 ", True, 80.00),
])
def test_cenarios_limite_e_combinados(valor, cupom, vip, esperado):
    assert calcular_valor_final(valor, cupom, vip) == esperado


def test_compra_negativa():
    with pytest.raises(ValueError):
        calcular_valor_final(-10.0)
