bacterias_colonia = [1.2, 2.1, 3.3, 5.0, 7.8, 11.3, 16.6, 25.1, 37.8, 56.9]
porcentagem_crescimento = []
for bacteria in range(1, len(bacterias_colonia)):
    atual = bacterias_colonia[bacteria]
    anterior = bacterias_colonia[bacteria - 1]
    porcentagem_bacterias = ((atual - anterior) / anterior) * 100
    porcentagem_crescimento.append(porcentagem_bacterias)
print(f"A porcentagem de crescmento das bacterias é de {porcentagem_crescimento:.f2}")