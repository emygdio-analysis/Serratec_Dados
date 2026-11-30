"""
7) A padaria Hotpão vende uma certa quantidade de pães franceses e uma quantidade de broas a cada dia. Cada pãozinho custa R$ 0,50 e a broa custa
R$ 5,00. Ao final do dia, o dono quer saber quanto arrecadou com a venda dos pães e broas (juntos), e quanto deve guardar numa conta de poupança
(10% do total arrecadado). Você foi contratado para fazer os cálculos para o dono. Com base nestes fatos, faça um algoritmo para ler as quantidades de
pães e de broas, e depois calcular os dados solicitados.

"""

V_PAO = 0.5
V_BROA = 5

pao = int(input("Quantos Pães foram vendidos hoje ? "))
broa = int(input("Quantas Broas foram vendidas hoje ?"))

total = (V_PAO*pao)+(V_BROA*broa)
poupa = total*0.10

print(f"Total de vendas R${total:.2f}\nValor que deve ser guardado R${poupa:.2f}")

