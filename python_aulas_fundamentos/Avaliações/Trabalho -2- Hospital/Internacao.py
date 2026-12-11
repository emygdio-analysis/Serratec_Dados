import os
from Listar_Quartos import listar_quartos

#Função de criar os quartos estava sendo feita aqui , mas foi passada pra main , por ser uma função auxiliar e pequena .
def internacao(quartos, pacientes_internados, qtd_internacoes):
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print("=== INTERNAÇÃO ===")

        # Tratamento dos dados do paciente com try except.(Nome|telefone|data) obs: Foi reutilizado o mesmo padrão feito em consulta.
        while True:
            try:
                nome_internacao = input("Digite o nome do paciente: ").strip()
                if nome_internacao == "" or nome_internacao.isdigit():  # Verifica se toda a entrada é número
                    raise ValueError("Nome inválido! Não pode ficar vazio nem conter apenas números.")

                telefone = input("Digite o telefone de contato com ddd (apenas números): ").strip()
                if not telefone.isdigit() or len(telefone) < 8:
                    raise ValueError("Telefone inválido! Digite apenas números (mínimo 8 dígitos).")

                data = input("Digite a data da internação (apenas números, ex: 11122026): ").strip()
                if len(data) != 8 or not data.isdigit():  # Verifica se toda a entrada é número
                    raise ValueError("Data inválida! Digite exatamente 8 números (ex: 11122026).")

                break  # Sai do laço se todos os 3 campos estiverem corretos

            except ValueError as erro:
                print(f"\nErro: {erro} Tente novamente.\n")

        paciente_internacao = {
            "nome": nome_internacao,
            "telefone": telefone,
            "data": data,
        }

        # Verificar se o quarto está disponível e reservar
        while True:
            listar_quartos(quartos)

            try:
                escolha = int(input("\nDigite o número do quarto que deseja (1 a 20): "))
                if escolha < 1 or escolha > 20:
                    raise ValueError
            except ValueError:
                print("Valor inválido! Digite um número de 1 a 20.")
                input("Pressione ENTER para tentar novamente...")
                continue

            if quartos[escolha] == False:
                quartos[escolha] = True
                pacientes_internados[escolha] = paciente_internacao
                print("Quarto reservado com sucesso!")
                qtd_internacoes += 1
                break
            elif quartos[escolha] == True:
                print("Quarto Ocupado!")
                input("Pressione ENTER para escolher outro quarto...")
                continue
            else:
                print("Valor inválido")
                input("Pressione ENTER para tentar novamente...")
                continue

        # While na funçao toda pra poder internar mais de um paciente.
        continuar = input("\nDeseja internar outro paciente? (S/N): ").strip().upper()
        if continuar != "S":
            return qtd_internacoes