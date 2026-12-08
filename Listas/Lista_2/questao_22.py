#Questão 22 – Cadastro de estudante


def cadastrar_estudante():
    """Cadastra os dados de um estudante."""

    nome = input("Nome do estudante: ")
    matricula = input("Matrícula: ")
    curso = input("Curso: ")

    print("\nCadastro realizado com sucesso!")
    print("Nome:", nome)
    print("Matrícula:", matricula)
    print("Curso:", curso)


cadastrar_estudante()
