# QUESTÃO 32
def q32():
    cavalheiros = ["Aolia", "Shaka", "Mu", "Milo"]
    print("Quantidade inicial:", len(cavalheiros))
    cavalheiros.append("Aiolos")
    cavalheiros.insert(0, "Dohko")
    cavalheiros.remove("Milo")
    removido = cavalheiros.pop(0)
    cavalheiros.sort()
    print("Cavalheiro retirado da primeira posição:", removido)
    print("Cavalheiros em ordem alfabética:")
    for nome in cavalheiros:
        print(nome)
    print("Quantidade restante:", len(cavalheiros))
