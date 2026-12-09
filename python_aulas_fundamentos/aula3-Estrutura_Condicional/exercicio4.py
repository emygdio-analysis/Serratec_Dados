"""
4) Escreva um programa que funcione como uma calculadora simples de soma (+), subtração(-), multiplicação(*) e divisão(/)
Exemplo:
Entrada: 10 * 2
Saída esperada: 10 * 2 = 20
"""
numero1 = float(input("Digite o primeiro numero: "))
operacao = input("Digite a operação(+, -, *, ou /): ")
numero2 = float(input("Digite o segundo numero: "))

resultado = None

match operacao:
      
    case "+":
        resultado = numero1+numero2
    case "-":
        resultado = numero1-numero2
    case "*":
        resultado = numero1*numero2
    case "/":
        if numero2 != 0:
            resultado = numero1/numero2
        else:
            print("Divisão por zero")
    case _:
        print("Resultado inválido")

if resultado is not None:
    print(f"{numero1} {operacao} {numero2} = {resultado}")

