lista = []
doces = 0
amargos = 0
for i in range(10):
    ids = int(input("Digite o id: "))
    lista.append(ids)
for produtos in lista:
    if produtos % 2 == 0:
        doces += 1
    else:
        amargos += 1 
print(f"A quantidades de doces é : {doces} e a quantidade de amargos é : {amargos}")