# QUESTÃO 14
def q14():
    n = ler_int("Número inteiro não negativo: ")
    if n < 0:
        print("Não é possível calcular o fatorial de número negativo.")
        return
    fatorial = 1
    for i in range(2, n + 1):
        fatorial *= i
    print(f"{n}! = {fatorial}")
