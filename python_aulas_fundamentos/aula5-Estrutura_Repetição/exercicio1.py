"""
1)Pedir o usuário para digitar um número e mostrar a tabuada desse número
"""

numero = int(input("Digite um número: "))

for i in range (1,11):
    resultado = numero * i
    print (f"{numero} x {i} = {resultado}")