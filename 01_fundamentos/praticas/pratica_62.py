#pratica 62 dicionario filtro mais maior 
alunos = {
    "Ana": 7.5,
    "Carlos": 8.0,
    "João": 9.5,
    "Maria": 6.0,
    "Pedro": 8.5,
    "Lucas": 9.0 }
maior = 0
qtd = 0
soma = 0
nome = ""
for chave in alunos:
    if alunos[chave] >= 8:
        soma = soma + alunos[chave]
        qtd = qtd + 1
    if alunos[chave] > maior:
        maior = alunos[chave]
        nome = chave
print(maior, nome, qtd, soma)