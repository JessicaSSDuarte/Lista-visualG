# QUESTÃO 23
def q23():
    codigos = [ler_int(f"Código do evento {i+1}: ") for i in range(10)]
    frequencias = {}
    for codigo in codigos:
        frequencias[codigo] = frequencias.get(codigo, 0) + 1
    print("Frequência dos códigos:")
    for codigo, quantidade in sorted(frequencias.items()):
        print(f"Código {codigo}: {quantidade} ocorrência(s)")
