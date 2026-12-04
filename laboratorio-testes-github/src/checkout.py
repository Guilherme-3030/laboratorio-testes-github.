"""Módulo de checkout: descontos e frete."""


def calcular_valor_final(valor_compra: float, cupom: str = None,
                         e_vip: bool = False) -> float:
    """Calcula o total da compra considerando o cupom e o frete."""
    if valor_compra <= 0:
        raise ValueError("O valor da compra deve ser maior que zero.")

    desconto = 0.0
    if cupom:
        cupom_limpo = cupom.strip().upper()
        if cupom_limpo == "VERAO10":
            desconto = 0.10
        elif cupom_limpo == "FESTA20":
            desconto = 0.20
        elif cupom_limpo == "INVERNO20":
            raise ValueError("O cupom informado esta expirado.")
        else:
            raise ValueError("Cupom invalido.")

    valor_com_desconto = valor_compra * (1 - desconto)

    # Regra de frete
    if e_vip or valor_com_desconto >= 200.0:
        frete = 0.0
    else:
        frete = 20.0

    return round(valor_com_desconto + frete, 2)
