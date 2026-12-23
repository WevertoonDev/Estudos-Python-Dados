#pratica 60 agora vamos filtar
alunos = {
    "Ana": 8.5,
    "Carlos": 6.0,
    "João": 9.0,
    "Maria": 5.5
}
for chave in alunos:
    if alunos[chave] >= 7:
        print(chave, alunos[chave])