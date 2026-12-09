gabarito = ['D', 'A', 'C', 'B', 'A', 'D', 'C', 'C', 'A', 'B']
respostas = []
nota = 0
for i in range(10):
    resposta = input("Digite a resposta do gabarito: ")
    resposta = resposta.upper()
    respostas.append(resposta)
for i in range(10):
    if respostas[i] ==  gabarito[i]:
        nota += 1
print(nota)