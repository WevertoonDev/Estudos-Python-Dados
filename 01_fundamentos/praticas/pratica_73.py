#pratica 71 dicionario + logica
estoque = {
    "Arroz": 12,
    "Feijão": 4,
    "Café": 8,
    "Macarrão": 15,
    "Açúcar": 3,
    "Leite": 10,
    "Farinha": 6
}
qtd_m = 0
total = 0
maior = None
nome = None
menor = None 
nome_m = None
qtd_maior = 0
soma = 0
for chave in estoque:
    total = total + estoque[chave]
    if estoque[chave] < 7:
        qtd_m = qtd_m + 1
    if maior is None:
        maior = estoque[chave]
        nome = chave
    elif estoque[chave] > maior:
        maior = estoque[chave]
        nome = chave
    if menor is None:
        menor = estoque[chave]
        nome_m = chave
    elif estoque[chave] < menor:
        menor = estoque[chave]
        nome_m = chave
    if estoque[chave] >= 10:
        qtd_maior = qtd_maior + 1
        soma = soma + estoque[chave]
print(qtd_m, total, maior, nome, menor, nome_m, qtd_maior, soma)

#pratica 72 dicionarios + logica
produtos = {
    "Arroz": 25,
    "Feijão": 12,
    "Café": 8,
    "Macarrão": 30,
    "Açúcar": 5,
    "Farinha": 18
}
qtd = 0
soma = 0
maior = None
nome = None
for chave in produtos:
    if produtos[chave] >= 15:
        qtd = qtd + 1
        soma = soma + produtos[chave]
        if maior is None:
            maior = produtos[chave]
            nome = chave
        elif produtos[chave] > maior:
            maior = produtos[chave]
            nome = chave
print(qtd, soma, maior, nome)