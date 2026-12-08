# QUESTÃO 25
def q25():
    matriz = []
    for linha in range(4):
        valores = [ler_float(f"Sensor - linha {linha+1}, coluna {col+1}: ") for col in range(3)]
        matriz.append(valores)
    repetidos = []
    todos = [v for linha in matriz for v in linha]
    for valor in set(todos):
        if todos.count(valor) > 1:
            repetidos.append(valor)
    print("Matriz:")
    for linha in matriz:
        print(linha)
    if repetidos:
        print("Atenção: existem valores repetidos:", sorted(repetidos))
    else:
        print("Não foram encontrados valores repetidos.")
