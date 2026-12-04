"""
2) Escreva um programa que remova todos os elementos ímpares de uma lista.

"""

numeros = [10, 45 ,78,87, 29 ,91]

for i in numeros [:] :
    if i%2 != 0:
        numeros.remove(i)

print(f"{numeros}")