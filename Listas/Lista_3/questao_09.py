# QUESTÃO 09
def q09():
    inicio = ler_int("Primeiro número do intervalo: ")
    fim = ler_int("Último número do intervalo: ")
    if inicio > fim:
        inicio, fim = fim, inicio
    valores = list(range(inicio, fim + 1))
    print("Média dos números do intervalo:", sum(valores) / len(valores))
