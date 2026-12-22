#pratica 60 dicionario + contador 
alunos = {
    "Ana": 8.5,
    "Carlos": 6.0,
    "João": 9.0,
    "Maria": 5.5,
    "Pedro": 7.5
}
soma = 0
qtd = 0
for chave in alunos:
    if alunos[chave] >= 7:
        qtd = qtd + 1
        soma = soma + alunos[chave]
media = soma / qtd
print(qtd, soma, media)