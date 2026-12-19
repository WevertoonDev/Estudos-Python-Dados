
#pratica 63 dicionarios + vrias informaçoes
alunos = {
    "Ana": 7.0,
    "Carlos": 5.5,
    "João": 9.0,
    "Maria": 8.5,
    "Pedro": 6.0,
    "Lucas": 10.0 }
media = None
qtd = 0
soma = 0
maior = 0
nome = ""
menor = 999
nome_m = ""
for chave in alunos:
    soma = soma + alunos[chave]
    if alunos[chave] >= 7:
        qtd = qtd + 1
    if alunos[chave] > maior:
        maior = alunos[chave]
        nome = chave
    if alunos[chave] < menor:
        menor = alunos[chave]
        nome_m = chave
media = soma / len(alunos)
print(media, qtd, soma, maior, nome, menor, nome_m)