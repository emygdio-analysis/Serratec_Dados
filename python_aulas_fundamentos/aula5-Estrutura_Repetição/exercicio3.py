"""
3)Fazer um algoritmo para que seja lida uma 
determinada quantidade de números. 
O usuário deverá ser perguntado se deseja continuar (S/s) caso outro caracter for digitado o programa será finalizado somando
 o total dos números digitados e exibindo a média.
"""
quantidade = 0
soma = 0
numero = 0
resposta = "s"


while resposta == "S" or resposta == "s":
    numero = float(input("Digite o número  "))
    quantidade = quantidade + 1
    soma = soma  + numero
    resposta = input("Digite S ou s para continuar")
    
    
media = soma / quantidade

print(f"A soma total foi {soma} e a média foi {media:.2f}")
    


