nome = input("Nome do cliente")
saldo = float(input("Digite o saldo do cliente: "))
saque = float(input("Digite o valor de saque: "))


if saque <= 0 :
    print("Valor do saque inválido") 

elif saque > saldo :
    print("Valor insuficiente")

else:
    saldo -= saque
    #saldo = saldo - saque
    print(f"Saque realizado com sucesso.\n Seu saldo atual é R${saldo:2f}")
