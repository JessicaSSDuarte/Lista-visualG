#Questão 16 – Dicionário de estudantes e notas


estudantes = {
    "João": 8.0,
    "Maria": 9.0,
    "Pedro": 6.5
}

for nome, nota in estudantes.items():
    print("Aluno:", nome)
    print("Nota final:", nota)

    if nota >= 7.0:
        print("Situação: Aprovado")
    else:
        print("Situação: Reprovado")

    print("-------------------")
