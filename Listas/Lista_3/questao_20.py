# QUESTÃO 20
def q20():
    medidas = [ler_float(f"Memória utilizada no teste {i+1}: ") for i in range(5)]
    print("Soma das cinco medições:", sum(medidas))
