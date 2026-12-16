votos = {
    'Design 1': 1334,
    'Design 2': 982,
    'Design 3': 1751,
    'Design 4': 210,
    'Design 5': 1811
}
total = 0
nome = None
vencedor = None
for votados in votos:
    total += votos[votados]
    if vencedor is None:
        vencedor = votos[votados]
        nome = votados
    elif votos[votados] > vencedor:
        vencedor = votos[votados]
        nome = votados
porcentagem = (vencedor/ total)* 100
print(f"O total de votos foi de {total}, o vencendor foi {vencedor} e o nome é {nome},  a porcentagem é {porcentagem:.2f}")