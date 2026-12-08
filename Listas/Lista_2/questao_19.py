#Questão 19 – Boletim escolar


alunos = {
    "João": {
        "Nota 1": 8.0,
        "Nota 2": 7.5
    },
    "Maria": {
        "Nota 1": 9.0,
        "Nota 2": 8.5
    }
}

for nome, notas in alunos.items():
    media = (notas["Nota 1"] + notas["Nota 2"]) / 2

    print("Aluno:", nome)
    print("Nota 1:", notas["Nota 1"])
    print("Nota 2:", notas["Nota 2"])
    print("Média:", media)

    if media >= 7.0:
        print("Situação: Aprovado")
    else:
        print("Situação: Reprovado")

    print("-------------------")
