"""
1) Leia um número e retorne como resposta se ele é positivo, negativo ou zero. 
"""

x = int(input("Insira um número"))

if x < 0:
    print("Negativo")
elif x == 0:
    print("Zero")
else:
    print("Positivo")