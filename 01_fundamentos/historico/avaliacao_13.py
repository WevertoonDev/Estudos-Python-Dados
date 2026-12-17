salarios = [1172, 1644, 2617, 5130, 5532, 6341, 6650, 7238, 7685, 7782, 7903]
maior = None
qtd = 0
total = 0
dic_abonos = {}
for salario in salarios:
    abono = salario * 0.1
    if abono < 200:
        abono = 200
    dic_abonos[salario] = abono
    print(abono)
for abono in dic_abonos.values():
    total += abono
    if abono == 200:
        qtd += 1
    if maior is None:
        maior = abono
    elif abono > maior:
        maior = abono 
print(total, qtd, maior)