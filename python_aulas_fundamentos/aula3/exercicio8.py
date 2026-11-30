"""
8) Um motorista deseja colocar no seu tanque X reais de gasolina. Escreva um algoritmo para ler o preço do litro da gasolina e o valor do pagamento, e
exibir quantos litros ele conseguiu colocar no tanque.

"""

preco = float(input("Qual o preço da gasolina? R$"))
valor = float(input("Quanto quer pagar? R$"))


litros = (valor/preco)

print(f"Conseguiu comprar {litros:.1f}L")