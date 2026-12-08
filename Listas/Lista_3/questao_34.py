# QUESTÃO 34
def q34():
    equipamentos = []
    while True:
        nome = input("Nome do equipamento (ENTER para encerrar): ").strip()
        if not nome:
            break
        custo = ler_float("Custo estimado do reparo: R$ ")
        equipamentos.append({"nome": nome, "custo": custo})
    if not equipamentos:
        print("Nenhum equipamento cadastrado.")
        return
    maior = max(equipamentos, key=lambda e: e["custo"])
    print("\nEquipamentos cadastrados:")
    for e in equipamentos:
        print(f"{e['nome']}: R$ {e['custo']:.2f}")
    print(f"Maior custo: {maior['nome']} (R$ {maior['custo']:.2f})")
    with (BASE / "equipamentos_reparo.csv").open("w", newline="", encoding="utf-8") as arq:
        w = csv.DictWriter(arq, fieldnames=["nome", "custo"])
        w.writeheader()
        w.writerows(equipamentos)
    print("Dados salvos em equipamentos_reparo.csv")
