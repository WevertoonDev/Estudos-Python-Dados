#pratica 64 dicionario mais classificação
alunos = {
    "Ana": 8.5,
    "Carlos": 5.0,
    "João": 7.0,
    "Maria": 9.5,
    "Pedro": 6.5,
    "Lucas": 4.0 }
for chave in alunos:
    if alunos[chave] >= 7:
        print(chave, "Aprovado(a)")
    elif alunos[chave] >= 5 and alunos[chave] < 7:
        print(chave, "Recuperação")
    else:
        print(chave, "Reprovado")