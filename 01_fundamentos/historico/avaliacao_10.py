meses = [
    'Janeiro', 'Fevereiro', 'Março', 'Abril',
    'Maio', 'Junho', 'Julho', 'Agosto',
    'Setembro', 'Outubro', 'Novembro', 'Dezembro'
]
temperaturas_mensais = []
for i in range(12):
    temperaturas = float(input("Qual foi a temperatura: "))   
    temperaturas_mensais.append(temperaturas)
soma_temperatura = sum(temperaturas_mensais)
qtd_temperatura = len(temperaturas_mensais)
media_anual = soma_temperatura / qtd_temperatura
for i in range(12):
    if temperaturas_mensais[i] > media_anual:
        print(f"Média anual: {media_anual:.2f}°C")