#praica 69 dicionario  + logica
vendas = {
    "Ana": 3200.0,
    "Carlos": 1800.0,
    "João": 4500.0,
    "Maria": 2700.0,
    "Pedro": 5100.0,
    "Lucas": 1500.0,
    "Julia": 3900.0
}
total = 0
media = 0
qtd_acima = 0
qtd_abaixo = 0
soma_a = 0
maior = None
menor = None
qtd_menos = 0
for chave in vendas:
    total = total +vendas[chave]
media = total / len(vendas)
for chave in vendas:
    if vendas[chave] < 2000:
        qtd_menos = qtd_menos + 1
    if vendas[chave] > media:
        qtd_acima = qtd_acima + 1
        soma_a = soma_a + vendas[chave]
    if vendas[chave] < media:
        qtd_abaixo = qtd_abaixo + 1
    if maior is None:
        maior = vendas[chave]
    elif vendas[chave] > maior:
        maior = vendas[chave]
    if menor is None:
        menor = vendas[chave]
    elif vendas[chave] < menor:
        menor = vendas[chave]

print(total, media, qtd_acima, qtd_abaixo, soma_a, maior, menor, qtd_menos)