"""
Faça um programa para imprimir:
1
2 2
3 3 3
4 4 4 4
...
n n n n n n n n
Para um n informado pelo usuário. Use uma função que receba um valor n inteiro e imprima até a n-ésima linha.

"""

def numero(n):
    for i in range(1, n + 1):
        for j in range(i):
            print(i,end=" ")
        print()
            
    
    

n = int(input("Digite um número: "))

numero(n)

"""
def mostrar_linha(n):
    for i in range(1, n+1):
        linha = "" 
        for coluna in range(i):
            linha += f"{i}"
        print (linha)

n = int(input("Digite um número: "))

print(mostrar_linha(n))
"""
