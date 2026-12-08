#pratica 68 dicionarios + logicas
produtos = {
    "Arroz": 25.0,
    "Feijão": 8.5,
    "Café": 18.0,
    "Leite": 6.0,
    "Açúcar": 5.5,
    "Macarrão": 7.0 }
qtd = 0
soma = 0
mais_c = 0
nome = None
menor = None
nome_m = None
for chave in produtos:
    if produtos[chave] > 10:
        qtd = qtd + 1
        soma = soma + produtos[chave]
    if produtos[chave] > mais_c:
        mais_c = produtos[chave]
        nome = chave
    if menor is None:
        menor = produtos[chave]
        nome_m = chave
    elif produtos[chave] < menor:
        menor = produtos[chave]
        nome_m = chave
print(qtd, soma, mais_c, nome, menor, nome_m)