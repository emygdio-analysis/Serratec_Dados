"""
6) Criar um algoritmo para ler um tempo em segundos e fazer a impressão no console no seguinte formato:
hora:minuto:segundos

"""

segundos_t = int(input("Digite os segundos: "))

hora = segundos_t // 3600
resto = segundos_t %3600
min = resto //60
seg = resto % 60 

print(f"{hora} : {min} : {seg}")