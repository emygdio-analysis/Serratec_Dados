produtos = []
quantidades = []

while True:
    try:
        nome = input("Digite o nome do produto: ")

        if nome.strip() == "":
            raise ValueError("O nome não pode ficar vazio!")

        quantidade = int(input("Digite a quantidade: "))

        if quantidade < 0:
            raise ValueError("A quantidade não pode ser negativa!")

        if quantidade > 1000:
            raise ValueError("Quantidade máxima permitida: 1000!")

        produtos.append(nome)
        quantidades.append(quantidade)

    except ValueError as erro:
        print("Erro:", erro)
        continue

    
    while True:
        try:
            opcao = input(
                "Deseja cadastrar outro produto? (S/N): "
            ).upper()

            if opcao not in ["S", "N"]:
                raise ValueError("Digite apenas S ou N!")

            break

        except ValueError as erro:
            print("Erro:", erro)

    if opcao == "N":
        break

# Exiba todos os produtos cadastrados

# Calcule o total em estoque

print("Programa encerrado!")