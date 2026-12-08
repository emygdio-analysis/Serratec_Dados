nomes = ["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite o nome a ser procurado:")

for nome in nomes:
    if procurar.upper() == nome.upper():
        print("Nome encontrado!")
        break
else:
    print("nome não encontrado!")