# QUESTÃO 29
def q29():
    aprovados = reprovados = 0
    registros = []
    for i in range(10):
        nome = input(f"Nome do estudante {i+1}: ")
        n1 = ler_float("Primeira nota: ")
        n2 = ler_float("Segunda nota: ")
        media = (n1 + n2) / 2
        situacao = "APROVADO" if media >= 6 else "REPROVADO"
        aprovados += situacao == "APROVADO"
        reprovados += situacao == "REPROVADO"
        registros.append([nome, n1, n2, media, situacao])
        print(f"{nome}: média {media:.2f} - {situacao}")
    print("Aprovados:", aprovados, "| Reprovados:", reprovados)
    with (BASE / "notas.csv").open("w", newline="", encoding="utf-8") as arq:
        w = csv.writer(arq)
        w.writerow(["nome", "primeira_nota", "segunda_nota", "media", "situacao"])
        w.writerows(registros)
    print("Dados salvos em notas.csv")
