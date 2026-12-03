dia = int(input("Digite o Dia: "))
mes = int(input("Digite o Mês: "))
ano = int(input("Digite o Ano: "))
data_valida = True
if ano % 400 == 0 or (ano % 4 == 0 and ano % 100 != 0):
    bissexto = True
else:
    bissexto = False
if dia < 1 or dia > 31:
    data_valida = False
if mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12:
    print("Esse mês tem 31 dias")
elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
    print("Esse mês tem 30 dias")
if mes == 2 and bissexto == True and dia > 29:
     data_valida = False
elif mes == 2 and bissexto == False and dia > 28:
     data_valida = False
if mes < 1 or mes > 12:
    data_valida = False
if (mes == 4 or mes == 6 or mes == 9 or mes == 11) and dia > 30:
    data_valida = False
if data_valida:
    print("Data válida")
else:
    print("Data inválida")