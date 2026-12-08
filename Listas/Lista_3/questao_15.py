# QUESTÃO 15
def q15():
    valores = [ler_int(f"Identificador {i+1} (de 1 a 20): ") for i in range(10)]
    selecionados = [n for n in valores if 0 < n < 20 and n % 2 == 0]
    print("Identificadores pares, maiores que zero e menores que 20:", selecionados)
    if selecionados:
        print("Média:", sum(selecionados) / len(selecionados))
    else:
        print("Nenhum identificador atende aos critérios.")
