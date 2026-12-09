"""
Faça um programa para imprimir:
1
1 2
1 2 3
1 2 3 4
...
1 2 3 4 5 ... n-2 n-1 n
Para um n informado pelo usuário. Use uma função que receba um valor n inteiro e imprima até a n-ésima linha.
"""

def numero(n):
    numeros = "" 
    for i in range(1, n + 1):
        numeros = numeros + str(i) + " "
        
        print(numeros)
        
        
      
            
    
n = int(input("Digite um número: "))

numero(n)