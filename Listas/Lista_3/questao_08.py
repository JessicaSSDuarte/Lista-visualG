# QUESTÃO 08
def q08():
    n = ler_int("Número inteiro para a tabuada: ")
    print(f"Tabuada do {n}:")
    for i in range(1, 11):
        print(f"{n} x {i:2} = {n*i}")
