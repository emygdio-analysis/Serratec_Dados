"""
4)Criar um algoritmo que leia dois números inteiros e imprima a seguinte saída:
Dividendo, Div
"""

dividendo = int(input("Digite o dividendo: "))
divisor = int(input("Digite o divisor: "))

quociente = dividendo // divisor # divisao inteira ,somente o quociente
resto = dividendo % divisor #modulo, só aparece o resto

print(f"Dividendo: {dividendo}")
print(f"Divisor: {divisor}")
print(f"Quociente: {quociente}")
print(f"Resto: {resto}")