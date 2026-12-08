# QUESTÃO 18
def q18():
    equipamentos = []
    for i in range(5):
        nome = input(f"Nome do equipamento {i+1}: ")
        preco = ler_float("Preço: R$ ")
        equipamentos.append({"nome": nome, "preco": preco})
    equipamentos.sort(key=lambda x: x["preco"], reverse=True)
    print("Equipamentos do mais caro para o mais barato:")
    for item in equipamentos:
        print(f'{item["nome"]}: R$ {item["preco"]:.2f}')
