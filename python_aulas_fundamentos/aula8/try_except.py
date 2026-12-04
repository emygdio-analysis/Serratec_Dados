try:
    numero = int(input('Digite um número:'))
    print(60/numero)
    print("Continuação de programa...")
except:
    print('Não é possível dividir número por zero!')
print("Fim de programa!")


try:
    numero = int(input('Digite um número:'))
    print(60/numero) #caso digite 0 o código é abortado caindo na except:
    print("Continuação de programa...")
except ZeroDivisionError: # divisao por zero
    print('Não é possível dividir número por zero!')
except ValueError: # caracter invalido
    print("Caracteres invalidos na entrada de dados!")
except Exception :# trata todos erros sem distinção
    print("Ocorreu um erro inerperado!")
print("Fim de programa!")
