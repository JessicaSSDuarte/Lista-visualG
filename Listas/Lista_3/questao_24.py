# QUESTÃO 24
def q24():
    estudantes = []
    for i in range(10):
        nome = input(f"Nome do estudante {i+1}: ")
        n1 = ler_float("Nota da avaliação 1: ")
        n2 = ler_float("Nota da avaliação 2: ")
        n3 = ler_float("Nota da avaliação 3: ")
        media = (n1*3 + n2*4 + n3*3) / 10
        estudantes.append({"nome": nome, "nota1": n1, "nota2": n2, "nota3": n3, "media": media})
    melhor = max(estudantes, key=lambda x: x["media"])
    print("Estudante com maior média:", melhor["nome"], f"({melhor['media']:.2f})")
    with (BASE / "notas.csv").open("w", newline="", encoding="utf-8") as arq:
        campos = ["nome", "nota1", "nota2", "nota3", "media"]
        escritor = csv.DictWriter(arq, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(estudantes)
    print("Dados salvos em notas.csv")
