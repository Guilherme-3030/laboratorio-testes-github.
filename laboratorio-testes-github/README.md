# Laboratório de testes automatizados

Disciplina: Testes e Qualidade de Software — Professor Danilo Silva.

## Regras
- VERAO10: desconto de 10%; FESTA20: 20%.
- Cupons inválidos ou expirados: ValueError.
- Frete grátis para VIP ou subtotal após desconto >= R$ 200; caso contrário, R$ 20.
- Valor de compra menor ou igual a zero: ValueError.

## Correções em relação ao roteiro
O código inicial tinha a comparação de frete invertida e não implementava FESTA20. Os testes de R$ 200,00 e R$ 222,23 com VERAO10 também tinham valores esperados incompatíveis com a regra da seção 1. Foram corrigidos e incluídos testes adicionais para FESTA20, limite inferior e compra negativa.

## Executar no VS Code
```bash
python -m pip install -r requirements.txt
python -m pytest --cov=src --cov-report=term-missing tests/
```

## Publicar no GitHub
Crie um repositório vazio chamado `laboratorio-testes-github`. Abra esta pasta no VS Code e execute no terminal:
```bash
git init
git add .
git commit -m "Implementa checkout e testes automatizados"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/laboratorio-testes-github.git
git push -u origin main
```
Substitua SEU-USUARIO pelo seu usuário real. Na aba Actions, abra a execução do workflow e confira os logs. A execução local não substitui a confirmação do GitHub Actions.
