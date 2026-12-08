# QUESTÃO 12
def q12():
    valores = [ler_int(f"Código {i+1}: ") for i in range(10)]
    divisiveis = [n for n in valores if n % 3 == 0]
    print("Números divisíveis por 3:", divisiveis)
