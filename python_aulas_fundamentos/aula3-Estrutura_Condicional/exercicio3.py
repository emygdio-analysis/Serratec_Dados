"""
3) Escreva um programa que encontre o valor máximo entre 2 números
Exemplo:
Entrada:
Digite um número: 2
Digite outro número: 1
Saída:
O número 2 é maior que o número 1

"""
numero1 = int(input("Digite um Número"))
numero2 = int(input("Digite um Número"))
if numero1>numero2:
    print(f"O número {numero1} é maior que o número {numero2}")
elif numero1 == numero2:
    print("Números iguais")
else:
    print(f"O número {numero2} é maior que o número {numero1}")