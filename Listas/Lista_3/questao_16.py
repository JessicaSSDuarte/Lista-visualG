# QUESTÃO 16
def q16():
    inicio = ler_int("Limite inicial do intervalo: ")
    fim = ler_int("Limite final do intervalo: ")
    if inicio > fim:
        inicio, fim = fim, inicio
    valores = [n for n in range(inicio, fim + 1) if n % 7 == 0]
    print("Códigos múltiplos de 7:", valores)
    print("Quantidade:", len(valores))
