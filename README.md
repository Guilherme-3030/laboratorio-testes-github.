# Laboratório de Testes Automatizados — TDD

Projeto de checkout com Pytest e GitHub Actions. Disciplina: Testes e Qualidade de Software.

## Regras de negócio
- VERAO10: 10% de desconto; FESTA20: 20% de desconto.
- Cupons inválidos ou expirados geram ValueError.
- Frete grátis a partir de R$ 200,00 após desconto ou para clientes VIP.
- Nos demais casos, frete de R$ 20,00.

## Executar localmente

```bash
python -m pip install -r requirements.txt
python -m pytest --cov=src --cov-report=term-missing tests/
```

## Nova funcionalidade — BLACK30

Cupom BLACK30 concede 30% de desconto. Uma compra de R$ 100,00 com o cupom e frete padrão totaliza R$ 90,00.

Histórico local: BASE (testes iniciais), RED (teste novo falha), GREEN (implementação e teste aprovado). Na etapa REFACTOR, foi revisado o código; não foi necessária outra alteração na lógica. O merge deverá ser feito no Pull Request do GitHub após aprovação dos checks.
