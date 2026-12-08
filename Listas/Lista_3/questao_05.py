# QUESTÃO 05

def q05():
    portas = [n for n in range(201) if n % 5 == 0]
    print("Portas multiplas de 5 em ordem decrescente:")
    print(*sorted(portas, reverse=True), sep=", ")
