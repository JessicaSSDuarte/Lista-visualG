#Questão 20 – Sistema de Gerenciamento Acadêmico


def exibir_nome_do_programa():
    """Exibe o nome do sistema."""
    print("SISTEMA DE GERENCIAMENTO ACADÊMICO")


def exibir_menu():
    """Exibe as opções disponíveis."""
    print("\n1 - Cadastrar estudante")
    print("2 - Listar estudantes")
    print("3 - Alterar situação")
    print("0 - Sair")


def cadastrar_estudante():
    """Exibe a opção de cadastro."""
    print("Opção Cadastrar estudante selecionada.")


def listar_estudantes():
    """Exibe a opção de listagem."""
    print("Opção Listar estudantes selecionada.")


def alterar_situacao_estudante():
    """Exibe a opção de alteração."""
    print("Opção Alterar situação selecionada.")


def opcao_invalida():
    """Informa que a opção é inválida."""
    print("A opção escolhida não existe.")


def finalizar_programa():
    """Encerra o sistema."""
    print("O sistema está sendo encerrado.")


def main():
    """Coordena a execução do programa."""
    exibir_nome_do_programa()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_estudante()
        elif opcao == "2":
            listar_estudantes()
        elif opcao == "3":
            alterar_situacao_estudante()
        elif opcao == "0":
            finalizar_programa()
            break
        else:
            opcao_invalida()


main()
