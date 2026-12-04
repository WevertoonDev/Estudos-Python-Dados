#pratica 69 dicionario + logica 
vendas = {
    "Ana": 1200.0,
    "Carlos": 800.0,
    "João": 1500.0,
    "Maria": 600.0,
    "Pedro": 1100.0,
    "Lucas": 450.0 }
total = 0
media = 0
acima_media = 0
maior = None
nome = None
menor = None
nome_m = None
soma_a = 0
for chave in vendas:
    total = total + vendas[chave]
media = total / len(vendas)
for chave in vendas:
    if vendas[chave] > media:
        soma_a = soma_a + vendas[chave]
        acima_media = acima_media + 1
    if maior is None:
        maior = vendas[chave]
        nome = chave
    elif vendas[chave] > maior:
        maior = vendas[chave]
        nome = chave
    if menor is None:
        menor = vendas[chave]
        nome_m = chave
    elif vendas[chave] < menor:
        menor = vendas[chave]
        nome_m = chave
print(total, media, acima_media, maior, nome, menor, nome_m, soma_a)