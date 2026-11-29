#pratica 76 Dicionario mais logica 
produtos = {
    "Arroz": 25.0,
    "Feijão": 12.0,
    "Café": 18.0,
    "Macarrão": 30.0,
    "Açúcar": 8.0,
    "Farinha": 15.0
}
qtd = 0 
soma = 0 
media = 0
nome = None
maior_p = None
for chave in produtos:
    if produtos[chave] >= 15:
        qtd = qtd + 1
        soma = soma +produtos[chave]
        if maior_p is None:
            maior_p = produtos[chave]
            nome = chave
        elif produtos[chave] > maior_p:
            maior_p = produtos[chave]
            nome = chave 
media = soma / qtd
print(qtd, soma, media, nome, maior_p)