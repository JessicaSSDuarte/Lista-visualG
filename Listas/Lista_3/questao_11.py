# QUESTÃO 11
def q11():
    valores = [ler_int(f"Valor do período {i+1}: ") for i in range(15)]
    print("Maior valor observado:", max(valores))
    print("Soma dos valores:", sum(valores))
