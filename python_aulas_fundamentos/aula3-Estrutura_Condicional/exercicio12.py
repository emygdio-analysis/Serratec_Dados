# 12) Criar um algoritmo para ler dois números do tipo inteiro e mostrar se um é multiplo do outro em qualquer ordem de digitação.

nu1 = int(input("Digite um número: "))
nu2 = int(input("Digite um número: "))

if nu1 == 0 and nu2 == 0 :
    print("Multiplos entre si")
elif nu1 == 0 :
    print(f"{nu1} é multiplo de {nu2} ")

elif nu2 == 0 :
    print(f"{nu2} é multiplo de {nu1}")

elif nu1 % nu2 == 0 and not(nu2 % nu1 == 0):
    print(f"{nu1} é multiplo de {nu2} ")

elif nu2 % nu1 == 0 and not(nu1 % nu2 == 0):
    print(f"{nu2} é multiplo de {nu1} ")

elif nu1 % nu2 == 0 and nu2 % nu1 == 0:
    print("Multiplos entre si")

else :
    print("Não são multiplos")


