#pratica 72 dicionario + logica 
funcionarios = {
    "Ana": 3200.0,
    "Carlos": 1800.0,
    "João": 4500.0,
    "Maria": 2700.0,
    "Pedro": 5100.0,
    "Lucas": 1500.0,
    "Julia": 3900.0,
    "Rafael": 2300.0
}
qtd_f = 0
soma = 0
media = 0
maior = None
menor = None
acima_m = 0
soma_a = 0
for chave in funcionarios:
    if funcionarios[chave] >= 2500:
        qtd_f = qtd_f + 1
        soma = soma + funcionarios[chave]
media = soma / qtd_f
for chave in funcionarios:
    if funcionarios[chave] >= 2500:
        if maior is None:
            maior = funcionarios[chave]
        elif funcionarios[chave] > maior:
            maior = funcionarios[chave]
        if menor is None:
            menor = funcionarios[chave]
        elif funcionarios[chave] < menor:
            menor = funcionarios[chave]
        if funcionarios[chave] > media:
            acima_m = acima_m + 1
            soma_a = soma_a + funcionarios[chave]

print(qtd_f, soma, media, maior, menor, acima_m, soma_a)