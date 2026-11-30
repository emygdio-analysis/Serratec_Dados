numero1 = float(input("Digite o primeiro numero: "))
operacao = input("Digite a operação(+, -, *, ou /): ")
numero2 = float(input("Digite o segundo numero: "))


match operacao:
      
    case "+":
        resultado = numero1+numero2
    case "-":
        resultado = numero1-numero2
    case "*":
        resultado = numero1*numero2
    case "/":
        resultado = numero1/numero2
    case _:
        print("Resultado inválido")


print(f"{numero1} {operacao} {numero2} = {resultado}")