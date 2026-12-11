dados_vendas = {
    'Produto A': 300,
    'Produto B': 80,
    'Produto C': 60,
    'Produto D': 200,
    'Produto E': 250,
    'Produto F': 30
}
total = 0
mais_v = None
nome = None
for dados in dados_vendas:
    total += dados_vendas[dados]
    if mais_v is None:
        mais_v = dados_vendas[dados]
        nome = dados
    elif dados_vendas[dados] > mais_v:
        mais_v = dados_vendas[dados]
        nome = dados
print(total, mais_v, nome)