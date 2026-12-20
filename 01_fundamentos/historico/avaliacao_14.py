dados = {
    'Área Norte': [2819, 7236],
    'Área Leste': [1440, 9492],
    'Área Sul': [5969, 7496],
    'Área Oeste': [14446, 49688],
    'Área Centro': [22558, 45148]
}
soma_media = 0
maior_soma = 0
maior_diversidade = ''
for itens, especies in dados.items():
    soma_especies = sum(especies)
    media = soma_especies / len(especies)
    media_area = itens
    soma_media += media
    if soma_especies > maior_soma:
        maior_soma = soma_especies
        maior_diversidade = media_area
    media_geral = soma_media / len(dados)
    print(f'A {itens} tem média de {media} espécies')