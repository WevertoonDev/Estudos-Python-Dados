dados = {
    'Setor A': [22, 26, 30, 30, 35, 38, 40, 56, 57, 65],
    'Setor B': [22, 24, 26, 33, 41, 49, 50, 54, 60, 64],
    'Setor C': [23, 26, 26, 29, 34, 35, 36, 41, 52, 56],
    'Setor D': [19, 20, 25, 27, 34, 39, 42, 44, 50, 65]
}
idade_total = 0
idade_a = 0
for setores, idade in dados.items():
    idade_total += sum(idade)
    media_funcionario = sum(idade) / len(idade)
media_total = idade_total / (len(dados) * len(idade))
for setores, idade in dados.items():
    if idade > media_total:
        idade_a += 1
print(media_funcionario, idade_total, idade_a, media_total)