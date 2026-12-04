#pratica 70 dicionario mais logica 
funcionarios = {
    "Ana": 3200.0,
    "Carlos": 2800.0,
    "João": 4500.0,
    "Maria": 2100.0,
    "Pedro": 3800.0,
    "Lucas": 1900.0
}
total = 0
media = 0
qtd_acima = 0
soma_a = 0
maior = None
valor_m = None
menor = None
valor_me = None
abaixo = 0
for chave in funcionarios:
    if funcionarios[chave] < 3000:
        abaixo = abaixo + 1
    total = total + funcionarios[chave]
media = total / len(funcionarios)
for chave in funcionarios:
    if funcionarios[chave] > media:
        qtd_acima = qtd_acima + 1
        soma_a = soma_a + funcionarios[chave]
    if maior is None:
        maior = funcionarios[chave]
        valor_m = funcionarios[chave]
    elif funcionarios[chave] > maior:
        maior = funcionarios[chave]
        valor_m = funcionarios[chave]
    if menor is None:
        menor = funcionarios[chave]
        valor_me = funcionarios[chave]
    elif funcionarios[chave] < menor:
        menor = funcionarios[chave]
        valor_me = funcionarios[chave]
print(total, media, qtd_acima, soma_a, maior, valor_m, menor, valor_me, abaixo)