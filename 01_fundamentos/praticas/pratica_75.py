#pratica 74 dicionario + logica 
alunos = {
    "João": 7.5,
    "Maria": 9.0,
    "Carlos": 5.5,
    "Ana": 8.0,
    "Pedro": 4.5,
    "Lucas": 6.5
}
qtd_a = 0
soma = 0 
media = 0
maior = None
nota = 0
for chave in alunos:
    if alunos[chave] >= 6:
        qtd_a = qtd_a + 1
        soma = soma + alunos[chave]
        if maior is None:
            maior = alunos[chave]
            nota = alunos[chave]
        elif alunos[chave ] > maior:
            maior = alunos[chave]
            nota = alunos[chave]
media = soma / qtd_a
print(qtd_a, soma, media, maior, nota)
