
#5) Uma empresa paga R$10.00 por hora normal trabalhada e R$ 15.00 por hora extra. Escreva um algoritmo que leia o total de horas normais trabalhadas e o total de horas extras trabalhadas por um empregado em um ano e calcule o salário anual deste trabalhador. 
#Exemplo : Entrada :  Digite o número de horas trabalhadas no ano : 1760 
#Digite o número de horas extras trabalhadas no ano : 400 
#Saída :    Seu salário anual é de : R$ 23600



horas_tra = float(input("Digite o número de horas trabalhadas: "))
horas_ext = float(input("Digite o número de horas extras: "))

total = horas_tra*10 + horas_ext*15

print(f"Salário anual {total:.2f}")
