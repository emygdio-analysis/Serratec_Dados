biblioteca = {
    "Use a Cabeça Java": {
        "autor": "Kathy Sierra",
        "ano": 2002,
        "status": "Disponível"
    },
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível"
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível"
    },
    "1984": {
        "autor": "George Orwell",
        "ano": 1949,
        "status": "Disponível"
    },
    "Extraordinário": {
        "autor": "R. J. Palacio",
        "ano": 2012,
        "status": "Disponível"
    }
}

while True:

    print("\n===== BIBLIOTECA =====")
    print("1 - Exibir todos os livros")
    print("2 - Pesquisar livro")
    print("3 - Cadastrar livro")
    print("4 - Alterar autor")
    print("5 - Excluir livro")
    print("6 - Quantidade de livros")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        for titulo, informacoes in biblioteca.items():
            
            print("\nTítulo:", titulo)
            print("Autor:", informacoes["autor"])
            print("Ano:", informacoes["ano"])
            print("Status:", informacoes["status"])

    elif opcao == "2":

        titulo = input("Digite o título: ")

        if titulo in biblioteca:

            print("Autor:", biblioteca[titulo]["autor"])
            print("Ano:", biblioteca[titulo]["ano"])
            print("Status:", biblioteca[titulo]["status"])
        else:

            print("Livro não encontrado.")

    elif opcao == "3":

        titulo = input("Digite o título: ")

        if titulo in biblioteca:

            print("Esse livro já está cadastrado.")

        else:

            autor = input("Digite o autor: ")
            ano = int(input("Digite o ano: "))

            biblioteca[titulo] = {
                "autor": autor,
                "ano": ano,
                "status": "Disponível"
            }

            print("Livro cadastrado!")

    elif opcao == "4":

        titulo = input("Digite o título: ")

        if titulo in biblioteca:

            novo_autor = input("Digite o novo autor: ")
            biblioteca[titulo]["autor"] = novo_autor
            print("Autor alterado!")

        else:

            print("Livro não encontrado.")

    elif opcao == "5":

        titulo = input("Digite o título: ")

        if titulo in biblioteca:

            del biblioteca[titulo]
            print("Livro excluído!")

        else:

            print("Livro não encontrado.")

    elif opcao == "6":

        print("Total de livros:", len(biblioteca))

    elif opcao == "0":

        print("Encerrando programa...")

        break

    else:
        print("Opção inválida!")