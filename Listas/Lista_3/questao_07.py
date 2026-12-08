# QUESTÃO 07
def q07():
    limite = ler_int("Informe um número inteiro positivo: ")
    if limite < 1:
        print("Informe um número maior que zero.")
        return
    for n in range(1, limite + 1):
        print(str(n) * n)
