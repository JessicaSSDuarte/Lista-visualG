# QUESTÃO 30 - módulo separado com as seis operações
def q30():
    from funcoes.calc import somar, subtrair, multiplicar, dividir, potencia, resto
    a = ler_float("Primeiro número: ")
    b = ler_float("Segundo número: ")
    print("1-Soma  2-Subtração  3-Multiplicação  4-Divisão  5-Potência  6-Resto")
    op = input("Operação: ")
    operacoes = {"1": somar, "2": subtrair, "3": multiplicar,
                 "4": dividir, "5": potencia, "6": resto}
    if op not in operacoes:
        print("Operação inválida.")
        return
    try:
        print("Resultado:", operacoes[op](a, b))
    except ZeroDivisionError:
        print("Não é possível dividir por zero.")
