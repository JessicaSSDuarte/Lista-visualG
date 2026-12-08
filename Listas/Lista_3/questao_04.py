# QUESTÃO 04
def q04():
    softwares = [input(f"Nome do software {i+1}: ") for i in range(5)]
    print("Lista original:", softwares)
    novo = input("Nome do novo software: ")
    softwares.append(novo)
    removido = softwares.pop(1)
    print("Software removido:", removido)
    print("Lista após as alterações:", softwares)
