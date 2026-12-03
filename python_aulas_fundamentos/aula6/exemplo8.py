paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]

pais = input("Digite o nome de um país: ")

for n in paises:
    if pais == n:
        print("País encontrado")
        break
else:
    print("País não encontrado")